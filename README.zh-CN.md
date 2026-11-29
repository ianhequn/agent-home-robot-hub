<p align="right"><a href="README.md">English</a> · <a href="https://ianhequn.github.io/agent-home-robot-hub/skills/sensor-onboarding/">中英文网页</a></p>

![sensor-onboarding：让每一条感知反馈都有据可查](skills/sensor-onboarding/assets/banner.svg)

<p align="center">
  <img alt="Agent Skills 格式就绪" src="https://img.shields.io/badge/Agent_Skills-%E6%A0%BC%E5%BC%8F%E5%B0%B1%E7%BB%AA-D8FF65?style=for-the-badge&labelColor=17231e">
  <img alt="跨 Agent 安装" src="https://img.shields.io/badge/Cross--agent-%E5%8F%AF%E5%AE%89%E8%A3%85-59E6C2?style=for-the-badge&labelColor=17231e">
  <img alt="Python 3.10 或更新版本" src="https://img.shields.io/badge/Python-3.10%2B-F0F5E9?style=for-the-badge&labelColor=17231e">
  <img alt="MIT 许可证" src="https://img.shields.io/badge/License-MIT-F0F5E9?style=for-the-badge&labelColor=17231e">
</p>

<p align="center">
  <img alt="Claude Code Skill" src="https://img.shields.io/badge/Claude-Skill-9B00A8?style=flat-square&labelColor=555555">
  <img alt="Cursor Compatible" src="https://img.shields.io/badge/Cursor-Compatible-178BC6?style=flat-square&labelColor=555555">
  <img alt="GitHub Copilot Ready" src="https://img.shields.io/badge/Copilot-Ready-65A30D?style=flat-square&labelColor=555555">
  <img alt="Antigravity Ready" src="https://img.shields.io/badge/Antigravity-Ready-ED7838?style=flat-square&labelColor=555555">
  <img alt="Codex Tested" src="https://img.shields.io/badge/Codex-Tested-0D9488?style=flat-square&labelColor=555555">
</p>

<p align="center"><sub>标识表示有 Skill 安装路径，不代表已经完成各 Agent 的端到端运行或真机测试。</sub></p>

# sensor-onboarding

**让每一条感知反馈都有据可查。** `sensor-onboarding` 是面向具身系统传感器接入的 [Agent Skill](skills/sensor-onboarding/SKILL.md)。它引导 Agent 从设备事实和录制观测出发，完成元数据检查、实物核对和可复查的接入记录。

配套的 **Embodied Feedback Harness** 把第一道质量门变成可运行工具：检查时间戳顺序、时钟域、预期坐标系与单位、采样间隔、延迟阈值和设备状态，并输出可保存的 JSON 报告。

> **长期目标：**为机器人、小车、机械臂和其他有传感器的设备建立共用的、基于证据的反馈接入入口。**当前 Core Edition：**一份可导入的 Skill 流程和一个在合成 JSONL 上验证的 Python 元数据检查器。长期目标是路线，不代表已完成通用硬件集成。

## 安装 Skill

安装 Node.js 22.20 或更新版本，并在使用 Agent 的项目目录运行 [Skills CLI](https://github.com/vercel-labs/skills)：

```bash
npx skills add https://github.com/ianhequn/agent-home-robot-hub --skill sensor-onboarding
```

安装器会检测支持的 Agent 并让你选择目标。也可以指定客户端，例如：

```bash
npx skills add https://github.com/ianhequn/agent-home-robot-hub --skill sensor-onboarding -a codex
```

安装后的 Skill 自带[观测契约](skills/sensor-onboarding/references/observation-contract.md)。**Python 检查器不随 Skill 一起安装**；要让 Agent 执行检查，仍需克隆本仓库。手动安装时，把完整的 `skills/sensor-onboarding/` 目录复制到 Agent 的 Skills 目录，保留目录根部的 `SKILL.md`。

| Agent 接入路径 | 接入方式 | 本项目验证范围 |
| --- | --- | --- |
| Codex | 使用 Skills CLI 安装。 | 已在隔离项目中用 GitHub URL 完成安装。 |
| Claude Code、Cursor、GitHub Copilot、Antigravity、Windsurf | 使用 Skills CLI 或客户端原生 Skill 目录。 | 本地来源安装已在隔离项目落位；未测试客户端运行时是否自动触发。[Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills) 与 [Antigravity](https://codelabs.developers.google.com/getting-started-with-antigravity-skills) 的官方文档支持 `SKILL.md`。 |
| 任何能读取 Markdown 的 Agent | 将 [`SKILL.md`](skills/sensor-onboarding/SKILL.md) 和[观测契约](skills/sensor-onboarding/references/observation-contract.md)作为任务上下文提供。 | 通用指令接入路径，不宣称自动发现。 |

**Agent ready** 表示同一流程既有 [Agent Skills](https://agentskills.io/specification) 原生路径，也有面向其他 Agent 的纯 Markdown 路径；不等于每个平台、每类传感器、每台机器人都已验证。运行检查器还需要本地文件和命令执行能力。

安装检查：GitHub URL 命令在隔离项目中为 Codex 安装了 Skill，并复制了 `SKILL.md` 与 `references/observation-contract.md`。本地来源安装也在 Claude Code、Cursor、Copilot、Antigravity、Windsurf 的目标位置完成。这些只验证安装路径，不代表自动调用或硬件行为已经验证。

## 运行反馈检查

```bash
git clone https://github.com/ianhequn/agent-home-robot-hub.git
cd agent-home-robot-hub
python -m feedback_harness validate examples/synthetic_lidar.jsonl \
  --expected-sensor-type laser_scan \
  --expected-frame lidar_scan_link \
  --expected-unit m \
  --max-delay-ms 100 --max-gap-ms 200
```

需要 Python 3.10 或更新版本；检查器没有第三方 Python 依赖。样例是**合成数据**，通过报告只能说明检查器在该样例上正常工作，不能证明物理雷达的标定正确。

<details>
<summary>合成雷达样例的报告</summary>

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

退出码 `0` 表示本次选定的元数据检查通过，`1` 表示存在问题或输入为空，`2` 表示参数或文件读取错误。详细契约见 [docs/feedback-harness.md](docs/feedback-harness.md)。

## 给 Agent 的任务示例

```text
使用 sensor-onboarding Skill 评估我的新激光雷达反馈。
先列出缺失的设备事实，再导出一段观测元数据 JSONL，
运行反馈检查，最后给出有证据的接入记录。
区分元数据检查与物理标定。
```

预期流程是**盘点 → 导出元数据 → 自动检查 → 实物核对 → 证据记录**。Skill 不生成或执行运动指令。

## 仓库内容

```text
agent-home-robot-hub/
├── skills/sensor-onboarding/
│   ├── SKILL.md                         Agent 入口
│   ├── references/observation-contract.md  可随 Skill 安装的契约
│   ├── README.md / README.zh-CN.md      Skill 说明
│   └── index.html                       中英文网页
├── feedback_harness/                    Python 检查器
├── examples/synthetic_lidar.jsonl       合成样例
├── tests/                                检查器测试
├── AGENTS.md                             通用 Markdown Agent 入口
├── .github/copilot-instructions.md        Copilot 仓库指引
└── docs/feedback-harness.md             观测详细契约
```

契约可识别 `laser_scan`、`imu`、`rgb`、`odometry` 和 `joint_state` 类型标签。**能识别标签，不代表已有对应驱动或原始数据适配器。** ROS 2 数据桥接、bag 导出、TF 查询、相机标定与真机验证仍待实现。

## 为什么做这件事

传感器能发布消息，Agent 仍需要知道它*何时采样*、*采用什么时钟*、*属于哪个坐标系*、*单位是什么*、*对应哪份标定*、*设备有没有报告故障*。这些是理解反馈的工程前提。Skill 提供有序流程，Harness 将其中一部分变成可重复的检查。

首版只检查**元数据**，不读取原始图像或点云。报告通过不能证明镜头已标定、雷达安装正确或机器人能安全导航。

## 版本阶段

| 版本阶段 | 状态 | 内容 |
| --- | --- | --- |
| **Core Edition** | 已发布 | Agent 接入流程、可随 Skill 安装的元数据契约、Python 检查器、合成样例与测试。 |
| **ROS Bridge Edition** | 计划中 | 从 Gazebo 和香橙派运行中导出真实 `LaserScan` 元数据，用同一套检查对照通过和失败案例。 |
| **Multi-Sensor Edition** | 计划中 | 增加 IMU、RGB 数据源适配，测量新增设备的工作量，并测试 Agent 运行时调用。 |

这些是开发阶段名称，不表示计划中的适配器已经实现。样例里的 `schema_version: "0.1"` 是当前检查器要求的协议字段，仍需保留。

更广的机器人项目和七个关联仓库仍保留在[项目总站文档](docs/project-hub.md)中。[中英文 Skill 网页](https://ianhequn.github.io/agent-home-robot-hub/skills/sensor-onboarding/)提供可视化入口。

## 开源许可

MIT，见 [LICENSE](LICENSE)。欢迎提交适配器或失败样例；请附数据来源、时钟与坐标假设、运行命令及预期报告。
