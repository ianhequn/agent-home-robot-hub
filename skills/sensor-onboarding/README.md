<p align="right"><a href="README.zh-CN.md">简体中文</a> · <a href="https://ianhequn.github.io/agent-home-robot-hub/skills/sensor-onboarding/">Bilingual website</a></p>

![sensor-onboarding banner](assets/banner.svg)

<p align="center">
  <img alt="Agent Skills format ready" src="https://img.shields.io/badge/Agent_Skills-format_ready-D8FF65?style=for-the-badge&labelColor=17231e">
  <img alt="Cross-agent importable" src="https://img.shields.io/badge/Cross--agent-importable-58E5C1?style=for-the-badge&labelColor=17231e">
  <img alt="Python 3.10+" src="https://img.shields.io/badge/Python-3.10%2B-F4F7EE?style=for-the-badge&labelColor=17231e">
  <img alt="MIT licensed" src="https://img.shields.io/badge/License-MIT-F4F7EE?style=for-the-badge&labelColor=17231e">
</p>

<p align="center">
  <img alt="Claude Code Skill" src="https://img.shields.io/badge/Claude-Skill-9B00A8?style=flat-square&labelColor=555555">
  <img alt="Cursor compatible" src="https://img.shields.io/badge/Cursor-Compatible-178BC6?style=flat-square&labelColor=555555">
  <img alt="GitHub Copilot ready" src="https://img.shields.io/badge/Copilot-Ready-65A30D?style=flat-square&labelColor=555555">
  <img alt="Antigravity ready" src="https://img.shields.io/badge/Antigravity-Ready-ED7838?style=flat-square&labelColor=555555">
  <img alt="Codex installation tested" src="https://img.shields.io/badge/Codex-Tested-0D9488?style=flat-square&labelColor=555555">
</p>

# sensor-onboarding

### Make every observation accountable.

**A Skill for onboarding sensor feedback into embodied systems with an explicit evidence trail.** It guides an agent through device inventory, observation metadata export, automated checks, physical verification, and a reviewable onboarding record. Paired with the [Embodied Feedback Harness](https://github.com/ianhequn/agent-home-robot-hub/blob/main/docs/feedback-harness.md), it turns ambiguous “the sensor is connected” claims into concrete questions: *when was it sampled, in which clock and frame, in what unit, with which calibration identifier, and in what device state?*

> **Big ambition, small verified core.** Our direction is an open, reusable trust boundary between sensors and agents across robots and other embodied devices. **Core Edition currently validates recorded JSONL metadata with synthetic data and unit tests.** ROS 2 adapters, real hardware calibration, and end-to-end runtime tests across agents are future work.

## What this contributes

| Layer | What is available now |
| --- | --- |
| Agent workflow | [`SKILL.md`](SKILL.md) gives a repeatable onboarding procedure and stops unsupported capability claims. |
| Observation contract | A small JSONL schema for sensor identity, timestamps, clock domains, frame, unit, calibration ID, and device status. |
| Executable quality gate | Zero-third-party-dependency Python CLI with a JSON report and meaningful exit codes. |
| Reproducible starting point | Synthetic LiDAR fixture and automated validator tests. |

**This is a foundation for portable embodied feedback, not a claim of universal sensor support.** The current accepted `sensor_type` labels are `laser_scan`, `imu`, `rgb`, `odometry`, and `joint_state`; this does not mean drivers or raw-data adapters for all five are implemented.

## Agent ready: what the badge means

The Skill follows the [Agent Skills directory format](https://agentskills.io/specification): a `sensor-onboarding/` folder containing a valid `SKILL.md`. That makes it **importable by agents that support this format**. The badge does **not** certify that every agent product has been installation-tested. The CLI runs separately in Python; an agent must have access to this repository and permission to run local commands.

| Agent environment | Route | Verification in this project |
| --- | --- | --- |
| Codex | Install or copy the Skill folder. | Skills CLI installation from the GitHub URL passed in an isolated Codex-targeted project. |
| Claude Code, Cursor, GitHub Copilot, Antigravity, Windsurf | Install or copy the Skill folder using that client's Skill mechanism. | Skills CLI local-source installation targets passed; runtime activation not tested. |
| Any agent that reads Markdown | Provide [`SKILL.md`](SKILL.md) and the [contract](references/observation-contract.md) as task context. | Manual, format-independent route; automatic discovery not claimed. |

### Install

With Node.js 22.20+ and the [Skills CLI](https://github.com/vercel-labs/skills), run:

```bash
npx skills add https://github.com/ianhequn/agent-home-robot-hub --skill sensor-onboarding
```

The CLI follows its documented repository installation pattern; **individual client sessions have not all been tested here**. For manual installation, clone this repository and copy the entire `skills/sensor-onboarding/` directory to your agent's configured Skills directory. Keep `SKILL.md` at the root of that copied directory. The Skill includes the [portable observation contract](references/observation-contract.md); the validator remains in the repository, so keep a local clone available when you want the agent to run it.

```bash
git clone https://github.com/ianhequn/agent-home-robot-hub.git
cd agent-home-robot-hub
python -m feedback_harness validate examples/synthetic_lidar.jsonl \
  --expected-sensor-type laser_scan \
  --expected-frame lidar_scan_link \
  --expected-unit m \
  --max-delay-ms 100 --max-gap-ms 200
```

Requires Python 3.10+. This sample contains **synthetic records**. A passing report proves the checker works on that fixture; it does not validate a physical LiDAR.

### Ask your agent

```text
Use the sensor-onboarding Skill to assess my new LiDAR feed.
List the missing device facts first, export a short observation metadata JSONL,
run the harness check, and produce an evidence-backed onboarding record.
Do not treat metadata passing as physical calibration proof.
```

Expected workflow: **identify the data source → capture timestamps and clock domains → check frame/unit/status → review the report → verify orientation and calibration against a known physical target → record what remains unverified.** The Skill never generates or executes motion commands.

## Read the report

The validator emits JSON with `records`, `sensors`, `passed`, and `issues`. Exit code `0` means the recorded metadata passed the selected checks; `1` means issues were found or the file is empty; `2` means an argument or file-read error. See the [portable Core Edition contract](references/observation-contract.md) and the [full project contract](https://github.com/ianhequn/agent-home-robot-hub/blob/main/docs/feedback-harness.md).

## Editions

| Edition | Status | Scope |
| --- | --- | --- |
| Core Edition | Available | Skill workflow, metadata contract and validator, synthetic fixture and tests. |
| ROS Bridge Edition | Planned | Export real `LaserScan` metadata from Gazebo and Orange Pi runs; publish failures as well as passes. |
| Multi-Sensor Edition | Planned | Add IMU and RGB adapters, measure integration effort, and test agent runtime use. |

The `schema_version: "0.1"` value in examples is a wire-format requirement of the current validator, not the public edition name.

## Project and license

This Skill is developed in the [Agent Home Robot Hub](https://github.com/ianhequn/agent-home-robot-hub), whose [project archive](https://github.com/ianhequn/agent-home-robot-hub/blob/main/docs/project-hub.md) links seven independent engineering repositories. It is released under the repository's [MIT License](https://github.com/ianhequn/agent-home-robot-hub/blob/main/LICENSE). The banner and page are original project assets; the presentation was inspired by the clarity of [GSAP AI Skills](https://github.com/greensock/gsap-skills), not copied from it.
