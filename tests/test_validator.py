import json
import tempfile
import unittest
from pathlib import Path

from feedback_harness.validator import validate_jsonl


BASE = {
    "schema_version": "0.1",
    "sensor_id": "lidar_front",
    "sensor_type": "laser_scan",
    "sample_time_ns": 1_000_000_000,
    "receive_time_ns": 1_020_000_000,
    "sample_clock_id": "ros_sim",
    "receive_clock_id": "ros_sim",
    "frame_id": "lidar_scan_link",
    "unit": "m",
    "calibration_id": "sim_urdf_v1",
    "device_status": "ok",
}


class FeedbackValidationTest(unittest.TestCase):
    def validate_records(self, records, **options):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "capture.jsonl"
            path.write_text("\n".join(json.dumps(row) for row in records), encoding="utf-8")
            return validate_jsonl(path, **options)

    def test_valid_sequence_passes(self):
        second = {**BASE, "sample_time_ns": 1_100_000_000, "receive_time_ns": 1_120_000_000}
        result = self.validate_records([BASE, second], max_gap_ms=150, expected_frame="lidar_scan_link")
        self.assertTrue(result["passed"])
        self.assertEqual(result["records"], 2)

    def test_rejects_uncomparable_clock_and_stale_feedback(self):
        wrong_clock = {**BASE, "receive_clock_id": "host_monotonic"}
        stale = {**BASE, "sensor_id": "lidar_rear", "receive_time_ns": 1_300_000_000}
        result = self.validate_records([wrong_clock, stale], max_delay_ms=100)
        self.assertEqual({item["code"] for item in result["issues"]}, {"CLOCK_MISMATCH", "STALE_OBSERVATION"})
        self.assertFalse(result["passed"])

    def test_detects_wrong_frame_and_time_regression(self):
        second = {**BASE, "sample_time_ns": 900_000_000, "receive_time_ns": 920_000_000, "frame_id": "base_link"}
        result = self.validate_records([BASE, second], expected_frame="lidar_scan_link")
        self.assertEqual({item["code"] for item in result["issues"]}, {"FRAME_MISMATCH", "NONMONOTONIC_SAMPLE"})

    def test_empty_input_fails(self):
        result = self.validate_records([])
        self.assertFalse(result["passed"])
        self.assertEqual(result["issues"][0]["code"], "EMPTY_INPUT")


if __name__ == "__main__":
    unittest.main()
