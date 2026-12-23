"""Unit tests for NearMissLens TTC/PET analyzer."""

from __future__ import annotations

import unittest
from pathlib import Path

from nearmiss_analyzer import (
    TrackPoint,
    ActorTrack,
    compute_instant_ttc,
    compute_path_intersection_pet,
    classify_severity,
    load_tracks,
    analyze_junction,
)


class TestNearMissAnalyzer(unittest.TestCase):
    def test_converging_head_on_ttc(self) -> None:
        a = TrackPoint(t=0.0, x=-10.0, y=0.0, vx=10.0, vy=0.0)
        b = TrackPoint(t=0.0, x=10.0, y=0.0, vx=-10.0, vy=0.0)
        ttc = compute_instant_ttc(a, b, 1.0, 1.0)
        self.assertIsNotNone(ttc)
        self.assertAlmostEqual(ttc, 1.0, places=2)

    def test_diverging_actors_return_none(self) -> None:
        a = TrackPoint(t=0.0, x=-10.0, y=0.0, vx=-5.0, vy=0.0)
        b = TrackPoint(t=0.0, x=10.0, y=0.0, vx=5.0, vy=0.0)
        self.assertIsNone(compute_instant_ttc(a, b, 1.0, 1.0))

    def test_parallel_safe_separation_returns_none(self) -> None:
        a = TrackPoint(t=0.0, x=-10.0, y=-5.0, vx=10.0, vy=0.0)
        b = TrackPoint(t=0.0, x=10.0, y=5.0, vx=-10.0, vy=0.0)
        self.assertIsNone(compute_instant_ttc(a, b, 1.0, 1.0))

    def test_zero_relative_velocity_returns_none(self) -> None:
        a = TrackPoint(t=0.0, x=0.0, y=0.0, vx=5.0, vy=0.0)
        b = TrackPoint(t=0.0, x=5.0, y=0.0, vx=5.0, vy=0.0)
        self.assertIsNone(compute_instant_ttc(a, b, 1.0, 1.0))

    def test_pet_crossing_paths(self) -> None:
        ta = ActorTrack(
            "J",
            "A",
            "car",
            [TrackPoint(t=0.0, x=-5.0, y=0.0, vx=5.0, vy=0.0), TrackPoint(t=1.0, x=0.0, y=0.0, vx=5.0, vy=0.0)],
        )
        tb = ActorTrack(
            "J",
            "B",
            "pedestrian",
            [TrackPoint(t=0.8, x=0.0, y=-1.0, vx=0.0, vy=1.0), TrackPoint(t=1.8, x=0.0, y=0.0, vx=0.0, vy=1.0)],
        )
        pet, cx, cy = compute_path_intersection_pet(ta, tb, conflict_radius_m=0.5)
        self.assertIsNotNone(pet)
        self.assertAlmostEqual(pet, 0.8, places=2)
        self.assertEqual((cx, cy), (0.0, 0.0))

    def test_severity_classification(self) -> None:
        self.assertEqual(classify_severity(1.2, None), "CRITICAL")
        self.assertEqual(classify_severity(None, 0.7), "CRITICAL")
        self.assertEqual(classify_severity(2.1, 2.8), "HIGH")
        self.assertEqual(classify_severity(3.1, 3.5), "MODERATE")
        self.assertEqual(classify_severity(4.5, 5.0), "SAFE")

    def test_end_to_end_ranking(self) -> None:
        csv_path = Path(__file__).parent / "sample_data" / "junction_trajectories.csv"
        grouped = load_tracks(csv_path)
        self.assertEqual(len(grouped), 3)
        reports = {jid: analyze_junction(jid, tracks) for jid, tracks in grouped.items()}
        # Uncontrolled junctions must rank dramatically higher than signalized baseline
        self.assertGreater(reports["J01_School_Crossing"]["risk_score_0_100"], 60)
        self.assertGreater(reports["J02_Highway_Merge"]["risk_score_0_100"], 60)
        self.assertLess(reports["J03_Signal_Junction"]["risk_score_0_100"], 20)


if __name__ == "__main__":
    unittest.main()
