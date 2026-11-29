"""Validate recorded observation metadata before it reaches an agent."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


REQUIRED_TEXT = (
    "sensor_id", "sensor_type", "sample_clock_id", "receive_clock_id",
    "frame_id", "unit", "calibration_id", "device_status",
)
REQUIRED_TIME = ("sample_time_ns", "receive_time_ns")
SENSOR_TYPES = {"laser_scan", "imu", "rgb", "odometry", "joint_state"}


def validate_jsonl(
    path: Path,
    *,
    max_delay_ms: float = 100.0,
    max_gap_ms: float | None = None,
    expected_frame: str | None = None,
    expected_unit: str | None = None,
    expected_sensor_type: str | None = None,
) -> dict[str, Any]:
    """Check metadata only. Timestamps must use the same nanosecond clock domain."""
    if max_delay_ms < 0 or (max_gap_ms is not None and max_gap_ms < 0):
        raise ValueError("delay and gap limits must be non-negative")

    issues: list[dict[str, Any]] = []
    last_sample: dict[str, tuple[str, int]] = {}
    count = 0

    def issue(line: int, code: str, detail: str) -> None:
        issues.append({"line": line, "code": code, "detail": detail})

    with path.open(encoding="utf-8") as stream:
        for line_number, raw in enumerate(stream, 1):
            if not raw.strip():
                continue
            count += 1
            try:
                record = json.loads(raw)
            except json.JSONDecodeError as exc:
                issue(line_number, "INVALID_JSON", exc.msg)
                continue
            if not isinstance(record, dict):
                issue(line_number, "INVALID_RECORD", "expected a JSON object")
                continue
            if record.get("schema_version") != "0.1":
                issue(line_number, "SCHEMA_VERSION", "expected schema_version 0.1")

            bad_text = [key for key in REQUIRED_TEXT if not isinstance(record.get(key), str) or not record[key].strip()]
            bad_time = [key for key in REQUIRED_TIME if type(record.get(key)) is not int or record[key] < 0]
            if bad_text or bad_time:
                issue(line_number, "MISSING_OR_INVALID_FIELD", ", ".join(bad_text + bad_time))
                continue
            sensor_id = record["sensor_id"]
            sensor_type = record["sensor_type"]
            sample_clock = record["sample_clock_id"]
            receive_clock = record["receive_clock_id"]
            sample = record["sample_time_ns"]
            receive = record["receive_time_ns"]

            if sensor_type not in SENSOR_TYPES:
                issue(line_number, "SENSOR_TYPE", f"unsupported type: {sensor_type}")
            if expected_sensor_type and sensor_type != expected_sensor_type:
                issue(line_number, "SENSOR_TYPE", f"expected {expected_sensor_type}, got {sensor_type}")
            if expected_frame and record["frame_id"] != expected_frame:
                issue(line_number, "FRAME_MISMATCH", f"expected {expected_frame}, got {record['frame_id']}")
            if expected_unit and record["unit"] != expected_unit:
                issue(line_number, "UNIT_MISMATCH", f"expected {expected_unit}, got {record['unit']}")
            if record["device_status"] != "ok":
                issue(line_number, "DEVICE_STATUS", f"device reports {record['device_status']}")
            if sample_clock != receive_clock:
                issue(line_number, "CLOCK_MISMATCH", "sample and receive timestamps are not comparable")
            else:
                delay = receive - sample
                if delay < 0:
                    issue(line_number, "TIME_ORDER", "receive_time_ns is earlier than sample_time_ns")
                elif delay > max_delay_ms * 1_000_000:
                    issue(line_number, "STALE_OBSERVATION", f"delay {delay / 1_000_000:.3f} ms")

            previous = last_sample.get(sensor_id)
            if previous:
                old_clock, old_time = previous
                if old_clock != sample_clock:
                    issue(line_number, "CLOCK_CHANGED", f"{old_clock} -> {sample_clock}")
                elif sample <= old_time:
                    issue(line_number, "NONMONOTONIC_SAMPLE", "sample timestamp did not increase")
                elif max_gap_ms is not None and sample - old_time > max_gap_ms * 1_000_000:
                    issue(line_number, "SAMPLE_GAP", f"gap {(sample - old_time) / 1_000_000:.3f} ms")
            last_sample[sensor_id] = (sample_clock, sample)

    return {
        "schema_version": "0.1",
        "source": str(path),
        "records": count,
        "sensors": sorted(last_sample),
        "passed": count > 0 and not issues,
        "issues": issues if count else [{"line": 0, "code": "EMPTY_INPUT", "detail": "no records found"}],
    }
