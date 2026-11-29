<p align="right"><a href="README.zh-CN.md">简体中文</a> · <a href="https://ianhequn.github.io/agent-home-robot-hub/skills/sensor-onboarding/?lang=en">Website</a></p>

![sensor-onboarding — make every observation accountable](skills/sensor-onboarding/assets/banner.svg)

<p align="center">
  <img alt="Agent Skills format" src="https://img.shields.io/badge/Agent_Skills-format_ready-D8FF65?style=for-the-badge&labelColor=17231e">
  <img alt="Cross-agent install" src="https://img.shields.io/badge/Cross--agent-installable-59E6C2?style=for-the-badge&labelColor=17231e">
  <img alt="Python 3.10 or newer" src="https://img.shields.io/badge/Python-3.10%2B-F0F5E9?style=for-the-badge&labelColor=17231e">
  <img alt="MIT License" src="https://img.shields.io/badge/License-MIT-F0F5E9?style=for-the-badge&labelColor=17231e">
</p>

<p align="center"><strong>Codex · Claude Code · Cursor · Windsurf · other Agent Skills clients</strong></p>

# sensor-onboarding

**Make every observation accountable.** `sensor-onboarding` is an [Agent Skill](skills/sensor-onboarding/SKILL.md) for introducing sensor feedback to an embodied system. It leads an agent from device facts and recorded observations to automated metadata checks, physical verification, and a reviewable onboarding record.

The companion **Embodied Feedback Harness** makes the first quality gate executable. It checks recorded feedback for timestamp order, clock-domain consistency, expected frame and unit, sample gaps, delay thresholds, and device status. It emits a JSON report that can be kept with the device record.

> **Our ambition:** a shared, evidence-driven entry point for feedback from robots, mobile platforms, manipulators, and other sensor-equipped devices. **What exists today:** one portable Skill workflow and a Python v0.1 metadata validator tested on synthetic JSONL. The ambition is a roadmap, not a claim of universal hardware integration.

## Install the Skill

With Node.js 22.20+ and the [Skills CLI](https://github.com/vercel-labs/skills), run this inside the project where you use your agent:

```bash
npx skills add https://github.com/ianhequn/agent-home-robot-hub --skill sensor-onboarding
```

The installer detects supported agents and lets you choose a target. To select one explicitly, use `-a`, for example:

```bash
npx skills add https://github.com/ianhequn/agent-home-robot-hub --skill sensor-onboarding -a codex
```

The installed Skill contains its own [observation contract](skills/sensor-onboarding/references/observation-contract.md). **The Python validator is not bundled into the Skill installation**; clone this repository when the agent needs to run the check. A manual installation also works: copy the entire `skills/sensor-onboarding/` folder into your agent's configured Skills directory, keeping `SKILL.md` at its root.

| Client | Skill use | Status here |
| --- | --- | --- |
| Codex | Install with the Skills CLI or copy the Skill directory. | Skills CLI installation from this GitHub URL passed in an isolated Codex-targeted project. |
| Claude Code, Cursor, Windsurf and other [Agent Skills](https://agentskills.io/specification) clients | Install with the Skills CLI or copy the Skill directory. | Format validated; individual client sessions have not been tested here. |
| GitHub Copilot or a client without this Skill loader | Point the client to [`SKILL.md`](skills/sensor-onboarding/SKILL.md) or adapt the instructions to its native mechanism. | Manual guidance; automatic loading is not claimed. |

**Agent ready** means the Skill follows the open directory format and can be installed through clients that support it. It does not certify every client, sensor, or robot. The installed agent also needs local file and command access to run the validator.

Installation check: the command above found one Skill and copied `SKILL.md` plus `references/observation-contract.md` to `.agents/skills/sensor-onboarding/` in an isolated Codex-targeted project. This checks installation, not automatic invocation or hardware behavior.

## Run the feedback check

```bash
git clone https://github.com/ianhequn/agent-home-robot-hub.git
cd agent-home-robot-hub
python -m feedback_harness validate examples/synthetic_lidar.jsonl \
  --expected-sensor-type laser_scan \
  --expected-frame lidar_scan_link \
  --expected-unit m \
  --max-delay-ms 100 --max-gap-ms 200
```

Python 3.10+ is required; the validator has no third-party Python dependencies. The sample is **synthetic**, so a passing report demonstrates the checker, not the calibration of a physical LiDAR.

<details>
<summary>Example report from the synthetic LiDAR fixture</summary>

```json
{
  "schema_version": "0.1",
  "source": "examples/synthetic_lidar.jsonl",
  "records": 3,
  "sensors": ["lidar_front"],
  "passed": true,
  "issues": []
}
```

</details>

Exit code `0` means this metadata passed the selected checks, `1` means an issue was found or the file was empty, and `2` means an argument or file-read error. The full checker contract is in [docs/feedback-harness.md](docs/feedback-harness.md).

## Ask an agent

```text
Use the sensor-onboarding Skill to assess my new LiDAR feed.
Identify missing device facts first. Export a short observation metadata JSONL,
run the feedback check, and write an evidence-backed onboarding record.
Distinguish metadata validation from physical calibration.
```

The intended path is **inventory → metadata export → automated check → physical cross-check → evidence record**. The Skill does not generate or execute motion commands.

## What is inside

```text
agent-home-robot-hub/
├── skills/sensor-onboarding/
│   ├── SKILL.md                         agent entry point
│   ├── references/observation-contract.md  portable schema and checks
│   ├── README.md / README.zh-CN.md      focused Skill documentation
│   └── index.html                       bilingual Skill website
├── feedback_harness/                    Python validator CLI
├── examples/synthetic_lidar.jsonl       synthetic input fixture
├── tests/                                validator tests
└── docs/feedback-harness.md             detailed v0.1 contract
```

The schema recognizes `laser_scan`, `imu`, `rgb`, `odometry`, and `joint_state` labels. **Recognizing a label is not a driver or raw-data adapter.** Source-specific ROS 2 bridges, bag exporters, TF lookups, camera calibration, and real-device validation remain to be built.

## Why this matters

When a sensor publishes data, an agent still needs to know *when* it was sampled, *which clock* its timestamps use, *where* its frame is, *what unit* the values use, *which calibration* the setup refers to, and *whether the device reports a fault*. These are engineering preconditions for interpreting feedback. The Skill gives an agent an orderly procedure; the Harness turns part of that procedure into a repeatable check.

This first version deliberately checks **metadata**, not raw images or point clouds. A valid report cannot establish that a lens is calibrated, a LiDAR is mounted correctly, or a robot can safely navigate.

## Roadmap

1. Export real `LaserScan` metadata from the existing Gazebo base and an Orange Pi run.
2. Compare simulation and hardware records with the same checks; publish failures as well as passes.
3. Add IMU and RGB source adapters and measure the work needed for each new device.
4. Test installation and use across agent clients, then report compatibility from evidence.

The broader robotics work and seven related repositories remain documented in the [project hub](docs/project-hub.md). The [bilingual Skill website](https://ianhequn.github.io/agent-home-robot-hub/skills/sensor-onboarding/) provides a visual introduction.

## License

MIT — see [LICENSE](LICENSE). Feedback and contributions are welcome; please include the data source, clock and frame assumptions, command, and expected report with new adapter or failure-case proposals.
