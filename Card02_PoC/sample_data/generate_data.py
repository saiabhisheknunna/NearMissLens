"""Generate deterministic, realistic multi-junction road trajectory data.

Produces `junction_trajectories.csv` with 3 representative Indian road scenarios:
  - J01_School_Crossing   (Uncontrolled T-junction near a school; high ped-2W risk)
  - J02_Highway_Merge     (Village-highway crossing; high speed & right-turn risk)
  - J03_Signal_Junction   (Signalized reference junction; low conflict baseline)

NOTE: This is synthetic benchmark data calibrated to realistic urban speeds and
dimensions so reviewers can reproduce every metric offline with zero private CCTV.
"""

from __future__ import annotations

import csv
import math
import random
from pathlib import Path

OUT_PATH = Path(__file__).parent / "junction_trajectories.csv"
DT = 0.2  # seconds per frame (5 Hz)


def emit_actor(
    writer: csv.writer,
    junction_id: str,
    scenario_t0: float,
    actor_id: str,
    actor_type: str,
    x0: float,
    y0: float,
    vx: float,
    vy: float,
    duration: float = 8.0,
) -> None:
    steps = int(duration / DT)
    for i in range(steps + 1):
        t = round(scenario_t0 + i * DT, 2)
        x = round(x0 + vx * (i * DT), 3)
        y = round(y0 + vy * (i * DT), 3)
        writer.writerow([junction_id, t, actor_id, actor_type, x, y, round(vx, 3), round(vy, 3)])


def main() -> None:
    rng = random.Random(42)
    with OUT_PATH.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["junction_id", "timestamp_s", "actor_id", "actor_type", "x_m", "y_m", "vx_mps", "vy_mps"])

        # ------------------------------------------------------------------
        # J01: Uncontrolled School Crossing (severe ped vs 2W/car near-misses)
        # ------------------------------------------------------------------
        # Event 1: Critical Ped vs Two-Wheeler (passes ~0.6s apart at origin)
        emit_actor(writer, "J01_School_Crossing", 0.0, "J01_P1", "pedestrian", -1.2, -5.0, 0.0, 1.4, 7.0)
        emit_actor(writer, "J01_School_Crossing", 0.0, "J01_2W1", "two_wheeler", -34.0, 0.0, 10.5, 0.0, 7.0)

        # Event 2: Critical Ped vs Car (tight TTC)
        emit_actor(writer, "J01_School_Crossing", 10.0, "J01_P2", "pedestrian", 2.0, 5.2, 0.0, -1.3, 8.0)
        emit_actor(writer, "J01_School_Crossing", 10.0, "J01_C1", "car", -45.0, 0.3, 12.2, 0.0, 8.0)

        # Event 3: High 2W vs 2W crossing conflict
        emit_actor(writer, "J01_School_Crossing", 20.0, "J01_2W2", "two_wheeler", -32.0, 0.5, 9.8, 0.0, 7.0)
        emit_actor(writer, "J01_School_Crossing", 20.0, "J01_2W3", "two_wheeler", 0.4, -28.0, 0.0, 7.2, 7.0)

        # Event 4: Critical Ped vs Two-Wheeler (child crossing slightly faster)
        emit_actor(writer, "J01_School_Crossing", 30.0, "J01_P3", "pedestrian", 0.0, -4.8, 0.0, 1.6, 6.5)
        emit_actor(writer, "J01_School_Crossing", 30.0, "J01_2W4", "two_wheeler", 36.0, 0.1, -11.0, 0.0, 6.5)

        # Event 5: Moderate Car vs Ped
        emit_actor(writer, "J01_School_Crossing", 40.0, "J01_P4", "pedestrian", -0.5, -5.5, 0.0, 1.35, 8.0)
        emit_actor(writer, "J01_School_Crossing", 40.0, "J01_C2", "car", -52.0, 0.0, 9.5, 0.0, 8.0)

        # Safe background passages (adds noise realism)
        for k in range(4):
            t0 = 52.0 + k * 9.0
            emit_actor(writer, "J01_School_Crossing", t0, f"J01_BG_C{k}", "car", -40.0, -3.5, 11.0, 0.0, 7.0)
            emit_actor(writer, "J01_School_Crossing", t0 + 1.0, f"J01_BG_P{k}", "pedestrian", 12.0, -5.0, 0.0, 1.25, 6.0)

        # ------------------------------------------------------------------
        # J02: Highway-Village Merge (high-speed car/truck vs turning 2W)
        # ------------------------------------------------------------------
        # Event 1: Critical Truck vs Ped
        emit_actor(writer, "J02_Highway_Merge", 0.0, "J02_T1", "truck", -64.0, 0.0, 16.5, 0.0, 7.0)
        emit_actor(writer, "J02_Highway_Merge", 0.0, "J02_P1", "pedestrian", 0.0, -5.6, 0.0, 1.35, 7.0)

        # Event 2: Critical Car vs 2W merging
        emit_actor(writer, "J02_Highway_Merge", 12.0, "J02_C1", "car", -68.0, 0.2, 18.0, 0.0, 7.0)
        emit_actor(writer, "J02_Highway_Merge", 12.0, "J02_2W1", "two_wheeler", 0.5, -24.0, 0.0, 6.8, 7.0)

        # Event 3: High Car vs Car right-turn conflict
        emit_actor(writer, "J02_Highway_Merge", 24.0, "J02_C2", "car", 60.0, 0.0, -16.0, 0.0, 7.0)
        emit_actor(writer, "J02_Highway_Merge", 24.0, "J02_C3", "car", -0.3, -22.0, 0.0, 6.5, 7.0)

        # Event 4: Critical Car vs Ped
        emit_actor(writer, "J02_Highway_Merge", 36.0, "J02_C4", "car", -62.0, 0.1, 17.2, 0.0, 7.0)
        emit_actor(writer, "J02_Highway_Merge", 36.0, "J02_P2", "pedestrian", 1.5, 5.4, 0.0, -1.45, 7.0)

        # Event 5: Moderate 2W vs Car
        emit_actor(writer, "J02_Highway_Merge", 48.0, "J02_C5", "car", -58.0, 0.4, 14.5, 0.0, 7.0)
        emit_actor(writer, "J02_Highway_Merge", 48.0, "J02_2W2", "two_wheeler", 0.0, 26.0, 0.0, -5.2, 7.0)

        # ------------------------------------------------------------------
        # J03: Signalized Reference Junction (well-separated, safe baseline)
        # ------------------------------------------------------------------
        for k in range(5):
            t0 = k * 12.0
            jitter = round(rng.uniform(-0.3, 0.3), 2)
            emit_actor(writer, "J03_Signal_Junction", t0, f"J03_C{k}", "car", -35.0, -3.5 + jitter, 9.0, 0.0, 7.0)
            emit_actor(writer, "J03_Signal_Junction", t0 + 3.5, f"J03_P{k}", "pedestrian", 14.0, -6.0, 0.0, 1.3, 6.0)
            emit_actor(writer, "J03_Signal_Junction", t0 + 0.5, f"J03_2W{k}", "two_wheeler", 34.0, 3.5, -8.5, 0.0, 7.0)

    print(f"Generated {OUT_PATH}")


if __name__ == "__main__":
    main()
