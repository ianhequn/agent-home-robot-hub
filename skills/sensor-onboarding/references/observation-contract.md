# Observation contract Core Edition

Read this file when you need to export sensor metadata or interpret a Harness report. It travels with the `sensor-onboarding` Skill when the folder is installed. The executable validator remains in the [source repository](https://github.com/ianhequn/agent-home-robot-hub).

## Record format

Write UTF-8 JSONL: one JSON object per nonempty line. Record metadata only. Keep raw images, point clouds, scans, and motion data in their original channel.

```json
{"schema_version":"0.1","sensor_id":"lidar_front","sensor_type":"laser_scan","sample_time_ns":1000000000,"receive_time_ns":1020000000,"sample_clock_id":"ros_sim","receive_clock_id":"ros_sim","frame_id":"lidar_scan_link","unit":"m","calibration_id":"sim_urdf_v1","device_status":"ok"}
```

The example is **synthetic**. Do not infer any physical calibration or hardware performance from it.

| Field | Meaning |
| --- | --- |
| `schema_version` | Must be the string `0.1`. |
| `sensor_id` | Nonempty identifier for this sensor instance. |
| `sensor_type` | One of `laser_scan`, `imu`, `rgb`, `odometry`, `joint_state`. A recognized label does not imply an adapter exists. |
| `sample_time_ns`, `receive_time_ns` | Nonnegative integer nanosecond timestamps, not booleans. |
| `sample_clock_id`, `receive_clock_id` | Nonempty clock-domain identifiers. If they differ, delay cannot be compared until clocks are synchronized or transformed. |
| `frame_id` | Nonempty coordinate-frame identifier. |
| `unit` | Nonempty unit identifier; the CLI may check it against an expected value. |
| `calibration_id` | Nonempty calibration or simulator-model identifier. Its presence does **not** prove calibration quality. |
| `device_status` | Current validator accepts `ok` as healthy and flags every other nonempty value. |

## Checks and result

The validator checks JSON structure and required fields, schema version, recognized sensor type, optional expected type/frame/unit, device status, comparable clock domains, receive time after sample time, delay threshold, per-sensor monotonic sample time, clock changes, and an optional maximum sampling gap. A clock mismatch is a failure; never fabricate a matching clock ID to make the report pass.

Run from a local clone of the repository:

```bash
python -m feedback_harness validate path/to/observations.jsonl \
  --expected-sensor-type laser_scan \
  --expected-frame lidar_scan_link \
  --expected-unit m \
  --max-delay-ms 100 --max-gap-ms 200
```

The report contains `schema_version`, `source`, `records`, `sensors`, `passed`, and `issues`. Exit `0`: metadata passed the selected checks. Exit `1`: issues found or empty input. Exit `2`: argument or file-read error. Thresholds are caller-supplied criteria, not measured project performance.

## Physical verification is separate

For real hardware, check sensor orientation, TF relationships, units, calibration parameters, and the mounting state against a known physical target. Note device conditions, data-source version, exact command, report, physical observations, and unresolved questions. A metadata pass alone is not a verified sensor integration. The full project contract is also available at [docs/feedback-harness.md](https://github.com/ianhequn/agent-home-robot-hub/blob/main/docs/feedback-harness.md).
