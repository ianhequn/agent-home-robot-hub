"""Command line entry point: python -m feedback_harness validate FILE.jsonl."""

import argparse
import json
from pathlib import Path

from .validator import validate_jsonl


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate embodied feedback metadata")
    parser.add_argument("command", choices=["validate"])
    parser.add_argument("path", type=Path, help="UTF-8 JSONL observation records")
    parser.add_argument("--max-delay-ms", type=float, default=100.0)
    parser.add_argument("--max-gap-ms", type=float)
    parser.add_argument("--expected-frame")
    parser.add_argument("--expected-unit")
    parser.add_argument("--expected-sensor-type")
    args = parser.parse_args()
    try:
        report = validate_jsonl(
            args.path,
            max_delay_ms=args.max_delay_ms,
            max_gap_ms=args.max_gap_ms,
            expected_frame=args.expected_frame,
            expected_unit=args.expected_unit,
            expected_sensor_type=args.expected_sensor_type,
        )
    except (OSError, ValueError) as exc:
        parser.exit(2, f"input error: {exc}\n")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
