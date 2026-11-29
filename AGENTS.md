# Agent guidance for this repository

This repository publishes the `sensor-onboarding` Skill and its companion feedback metadata checker.

- For a request to onboard or compare sensor feedback, read [`skills/sensor-onboarding/SKILL.md`](skills/sensor-onboarding/SKILL.md) and its [`references/observation-contract.md`](skills/sensor-onboarding/references/observation-contract.md). An agent without a Skill loader can follow those Markdown files directly.
- The executable validator lives in `feedback_harness/` and runs from the repository root with `python -m feedback_harness validate <recording.jsonl>`. Installing the Skill alone does not install the validator.
- Report the source and conditions of every result. The bundled JSONL is synthetic. Do not present a metadata pass as real-device calibration or a completed motion capability.
- For unrelated repository tasks, follow the user's request and the relevant files; do not force the sensor onboarding workflow.
