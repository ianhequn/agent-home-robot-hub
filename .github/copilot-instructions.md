# Copilot guidance

When the task concerns adding a sensor feed or aligning simulation and hardware observations, use `skills/sensor-onboarding/SKILL.md` and `skills/sensor-onboarding/references/observation-contract.md`. The Skill can also be installed into Copilot's Agent Skills directory; these repository instructions are a fallback when working directly in this source repository.

Run `python -m feedback_harness validate <recording.jsonl>` from the repository root only when a local Python environment and recording are available. Keep the checker report and state whether the source is synthetic, simulated, or physical hardware. A metadata pass does not verify calibration or authorize motion control.
