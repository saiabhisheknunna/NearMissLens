"""NearMissLens — Surrogate Safety Measure (TTC / PET) Near-Miss Analyzer.

Computes Time-to-Collision (TTC), Post-Encroachment Time (PET), Minimum Distance,
Junction Risk Score (0-100), and ROI-ranked low-cost road safety interventions
from timestamped trajectory CSV data.

Pure Python 3.9+ (standard library only) so reviewers can run and reproduce
every number immediately without installing heavy ML/CV frameworks.

Usage:
    python nearmiss_analyzer.py --input sample_data/junction_trajectories.csv --out results.json
"""

from __future__ import annotations

import argparse
import csv
import json
import math
from collections import defaultdict
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Dict, List, Optional, Tuple


# Standard traffic-engineering surrogate safety thresholds
TTC_CRITICAL_S = 1.5
TTC_HIGH_S = 2.5
TTC_MODERATE_S = 3.5

PET_CRITICAL_S = 1.0
PET_HIGH_S = 2.0
PET_MODERATE_S = 3.0

# Effective bounding-box radii (meters) for proximity checks
ACTOR_RADIUS_M = {
    "pedestrian": 0.45,
    "cyclist": 0.75,
    "two_wheeler": 0.90,
    "car": 1.85,
    "truck": 2.90,
}

# Severity weights for Vulnerable Road Users (VRU) and overall risk scoring
VRU_TYPES = {"pedestrian", "cyclist", "two_wheeler"}
SEVERITY_POINTS = {
    "CRITICAL": 20.0,
    "HIGH": 10.0,
    "MODERATE": 4.0,
    "SAFE": 0.0,
}


@dataclass(frozen=True)
class TrackPoint:
    t: float
    x: float
    y: float
    vx: float
    vy: float


@dataclass
class ActorTrack:
    junction_id: str
    actor_id: str
    actor_type: str
    points: List[TrackPoint]


@dataclass
class ConflictEvent:
    junction_id: str
    actor_a: str
    type_a: str
    actor_b: str
    type_b: str
    min_ttc_s: Optional[float]
    pet_s: Optional[float]
    min_distance_m: float
    conflict_x_m: float
    conflict_y_m: float
    peak_time_s: float
    max_approach_speed_kmh: float
    involves_vru: bool
    severity: str


@dataclass
class Intervention:
    name: str
    cost_inr_lakh: float
    expected_reduction_pct: int
    roi_score: float
    rationale: str


def load_tracks(csv_path: Path) -> Dict[str, Dict[str, ActorTrack]]:
    """Load CSV trajectories grouped by junction_id -> actor_id."""
    grouped: Dict[str, Dict[str, ActorTrack]] = defaultdict(dict)
    with csv_path.open("r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            jid = row["junction_id"].strip()
            aid = row["actor_id"].strip()
            atype = row["actor_type"].strip().lower()
            pt = TrackPoint(
                t=float(row["timestamp_s"]),
                x=float(row["x_m"]),
                y=float(row["y_m"]),
                vx=float(row["vx_mps"]),
                vy=float(row["vy_mps"]),
            )
            if aid not in grouped[jid]:
                grouped[jid][aid] = ActorTrack(jid, aid, atype, [])
            grouped[jid][aid].points.append(pt)

    for jid in grouped:
        for track in grouped[jid].values():
            track.points.sort(key=lambda p: p.t)
    return grouped


def compute_instant_ttc(
    a: TrackPoint,
    b: TrackPoint,
    radius_a: float,
    radius_b: float,
) -> Optional[float]:
    """Return constant-velocity projected TTC (seconds) if actors are converging within 5s."""
    dx = b.x - a.x
    dy = b.y - a.y
    dvx = b.vx - a.vx
    dvy = b.vy - a.vy

    rel_speed_sq = dvx * dvx + dvy * dvy
    if rel_speed_sq < 1e-6:
        return None

    # Time of closest point of approach (CPA)
    dot = dx * dvx + dy * dvy
    if dot >= 0.0:
        # Moving apart or already passed CPA
        return None

    t_cpa = -dot / rel_speed_sq
    if t_cpa <= 0.0 or t_cpa > 5.0:
        return None

    # Distance at CPA
    cx = dx + dvx * t_cpa
    cy = dy + dvy * t_cpa
    d_cpa = math.hypot(cx, cy)
    safe_gap = radius_a + radius_b + 0.6  # 0.6m lateral buffer

    if d_cpa <= safe_gap:
        return round(t_cpa, 3)
    return None


def compute_path_intersection_pet(
    track_a: ActorTrack,
    track_b: ActorTrack,
    conflict_radius_m: float = 2.0,
) -> Tuple[Optional[float], float, float]:
    """Estimate Post-Encroachment Time (PET) between two trajectories.

    Returns (pet_seconds, conflict_x, conflict_y). If paths never come within
    `conflict_radius_m`, returns (None, 0.0, 0.0).
    """
    best_dist = float("inf")
    best_pet: Optional[float] = None
    best_x, best_y = 0.0, 0.0

    for pa in track_a.points:
        for pb in track_b.points:
            d = math.hypot(pa.x - pb.x, pa.y - pb.y)
            if d <= conflict_radius_m:
                dt = abs(pa.t - pb.t)
                if best_pet is None or dt < best_pet or (abs(dt - best_pet) < 1e-6 and d < best_dist):
                    best_pet = dt
                    best_dist = d
                    best_x = (pa.x + pb.x) / 2.0
                    best_y = (pa.y + pb.y) / 2.0

    if best_pet is None:
        return None, 0.0, 0.0
    return round(best_pet, 3), round(best_x, 2), round(best_y, 2)


def classify_severity(min_ttc: Optional[float], pet: Optional[float]) -> str:
    """Classify near-miss severity from TTC and PET thresholds."""
    if (min_ttc is not None and min_ttc < TTC_CRITICAL_S) or (pet is not None and pet < PET_CRITICAL_S):
        return "CRITICAL"
    if (min_ttc is not None and min_ttc < TTC_HIGH_S) or (pet is not None and pet < PET_HIGH_S):
        return "HIGH"
    if (min_ttc is not None and min_ttc < TTC_MODERATE_S) or (pet is not None and pet < PET_MODERATE_S):
        return "MODERATE"
    return "SAFE"


def analyze_junction(junction_id: str, tracks: Dict[str, ActorTrack]) -> dict:
    """Analyze all actor pairs at a single junction and recommend interventions."""
    track_list = list(tracks.values())
    conflicts: List[ConflictEvent] = []

    for i in range(len(track_list)):
        for j in range(i + 1, len(track_list)):
            ta = track_list[i]
            tb = track_list[j]

            # Index points by timestamp for synchronized TTC checks
            map_b = {round(p.t, 2): p for p in tb.points}
            min_ttc: Optional[float] = None
            min_dist = float("inf")
            peak_t = 0.0
            peak_x, peak_y = 0.0, 0.0

            ra = ACTOR_RADIUS_M.get(ta.actor_type, 1.5)
            rb = ACTOR_RADIUS_M.get(tb.actor_type, 1.5)

            for pa in ta.points:
                pb = map_b.get(round(pa.t, 2))
                if pb is None:
                    continue
                d = math.hypot(pa.x - pb.x, pa.y - pb.y)
                if d < min_dist:
                    min_dist = d
                    peak_t = pa.t
                    peak_x = (pa.x + pb.x) / 2.0
                    peak_y = (pa.y + pb.y) / 2.0

                ttc = compute_instant_ttc(pa, pb, ra, rb)
                if ttc is not None and (min_ttc is None or ttc < min_ttc):
                    min_ttc = ttc

            # Skip pairs that never overlap within a 10s window
            if min_dist == float("inf"):
                continue

            pet, pet_x, pet_y = compute_path_intersection_pet(ta, tb, conflict_radius_m=max(ra + rb, 2.0))
            severity = classify_severity(min_ttc, pet)
            if severity == "SAFE":
                continue

            speed_a = max(math.hypot(p.vx, p.vy) for p in ta.points) * 3.6
            speed_b = max(math.hypot(p.vx, p.vy) for p in tb.points) * 3.6
            involves_vru = (ta.actor_type in VRU_TYPES) or (tb.actor_type in VRU_TYPES)

            cx, cy = (pet_x, pet_y) if pet is not None else (round(peak_x, 2), round(peak_y, 2))
            conflicts.append(
                ConflictEvent(
                    junction_id=junction_id,
                    actor_a=ta.actor_id,
                    type_a=ta.actor_type,
                    actor_b=tb.actor_id,
                    type_b=tb.actor_type,
                    min_ttc_s=min_ttc,
                    pet_s=pet,
                    min_distance_m=round(min_dist, 2),
                    conflict_x_m=cx,
                    conflict_y_m=cy,
                    peak_time_s=round(peak_t, 2),
                    max_approach_speed_kmh=round(max(speed_a, speed_b), 1),
                    involves_vru=involves_vru,
                    severity=severity,
                )
            )

    conflicts.sort(key=lambda c: (SEVERITY_POINTS[c.severity], -(c.pet_s if c.pet_s is not None else 9.0)), reverse=True)

    counts = {"CRITICAL": 0, "HIGH": 0, "MODERATE": 0}
    raw_score = 0.0
    vru_conflicts = 0
    max_speed = 0.0
    ped_involved = 0

    for c in conflicts:
        counts[c.severity] += 1
        weight = 1.25 if c.involves_vru else 1.0
        raw_score += SEVERITY_POINTS[c.severity] * weight
        if c.involves_vru:
            vru_conflicts += 1
        if "pedestrian" in (c.type_a, c.type_b):
            ped_involved += 1
        max_speed = max(max_speed, c.max_approach_speed_kmh)

    risk_score = min(100, round(raw_score))
    risk_tier = "CRITICAL" if risk_score >= 70 else ("ELEVATED" if risk_score >= 30 else "LOW")

    interventions = recommend_interventions(risk_score, ped_involved, max_speed, counts["CRITICAL"])

    return {
        "junction_id": junction_id,
        "total_actors": len(track_list),
        "risk_score_0_100": risk_score,
        "risk_tier": risk_tier,
        "conflict_counts": counts,
        "vru_conflicts": vru_conflicts,
        "max_approach_speed_kmh": round(max_speed, 1),
        "recommended_interventions": [asdict(iv) for iv in interventions],
        "conflicts": [asdict(c) for c in conflicts],
    }


def recommend_interventions(
    risk_score: int,
    ped_involved: int,
    max_speed_kmh: float,
    critical_count: int,
) -> List[Intervention]:
    """Map observed conflict physics to ROI-ranked low-cost road safety fixes."""
    if risk_score < 25:
        return [
            Intervention(
                name="Maintain Markings & Quarterly Re-Audit",
                cost_inr_lakh=0.05,
                expected_reduction_pct=10,
                roi_score=200.0,
                rationale="Low conflict baseline; continue routine monitoring.",
            )
        ]

    recs: List[Intervention] = []
    if critical_count > 0:
        recs.append(
            Intervention(
                name="Sightline Clearing / Corner Daylighting",
                cost_inr_lakh=0.12,
                expected_reduction_pct=18,
                roi_score=round(18 / 0.12, 1),
                rationale="Removes parked vehicles/vegetation blocking crossing visibility within 15 m.",
            )
        )
    if max_speed_kmh >= 40.0:
        recs.append(
            Intervention(
                name="Transverse Rumble Strips & Speed Warning Paint",
                cost_inr_lakh=0.35,
                expected_reduction_pct=32,
                roi_score=round(32 / 0.35, 1),
                rationale=f"Observed approach speeds up to {max_speed_kmh:.0f} km/h; forces deceleration before conflict zone.",
            )
        )
    if ped_involved >= 2:
        recs.append(
            Intervention(
                name="High-Visibility Zebra Crossing + Solar Flashing Beacon",
                cost_inr_lakh=0.30,
                expected_reduction_pct=30,
                roi_score=round(30 / 0.30, 1),
                rationale="Direct mitigation for repeated pedestrian near-misses during peak hours.",
            )
        )
    if max_speed_kmh >= 55.0 and ped_involved >= 1:
        recs.append(
            Intervention(
                name="Raised Pedestrian Refuge Island",
                cost_inr_lakh=1.80,
                expected_reduction_pct=48,
                roi_score=round(48 / 1.80, 1),
                rationale="Splits high-speed highway crossings into two safer single-direction stages.",
            )
        )

    recs.sort(key=lambda r: r.roi_score, reverse=True)
    return recs


def main() -> None:
    parser = argparse.ArgumentParser(description="NearMissLens TTC/PET Near-Miss Analyzer")
    parser.add_argument(
        "--input",
        type=Path,
        default=Path(__file__).parent / "sample_data" / "junction_trajectories.csv",
        help="Path to trajectory CSV file",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=Path(__file__).parent / "sample_results.json",
        help="Path to write JSON analysis report",
    )
    args = parser.parse_args()

    grouped = load_tracks(args.input)
    reports = [analyze_junction(jid, tracks) for jid, tracks in sorted(grouped.items())]
    reports.sort(key=lambda r: r["risk_score_0_100"], reverse=True)

    summary = {
        "tool": "NearMissLens v1.0",
        "input_file": str(args.input.name),
        "thresholds": {
            "ttc_critical_s": TTC_CRITICAL_S,
            "ttc_high_s": TTC_HIGH_S,
            "pet_critical_s": PET_CRITICAL_S,
            "pet_high_s": PET_HIGH_S,
        },
        "junctions": reports,
    }

    args.out.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    print("=" * 72)
    print("  NEARMISSLENS — PROACTIVE BLACKSPOT RANKING REPORT")
    print("=" * 72)
    for rank, r in enumerate(reports, 1):
        c = r["conflict_counts"]
        print(
            f"  #{rank} {r['junction_id']:<22} Risk: {r['risk_score_0_100']:>3}/100 "
            f"[{r['risk_tier']:<8}]  Crit:{c['CRITICAL']} High:{c['HIGH']} Mod:{c['MODERATE']} "
            f"VRU:{r['vru_conflicts']}"
        )
        top = r["recommended_interventions"][0]
        print(
            f"     -> Top ROI fix: {top['name']} "
            f"(~INR {top['cost_inr_lakh']:.2f}L, -{top['expected_reduction_pct']}% risk, ROI {top['roi_score']})"
        )
    print("=" * 72)
    print(f"Full JSON report saved to: {args.out}")


if __name__ == "__main__":
    main()
