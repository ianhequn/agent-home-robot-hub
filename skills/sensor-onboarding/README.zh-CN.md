<p align="right"><a href="README.md">English</a> · <a href="https://ianhequn.github.io/agent-home-robot-hub/skills/sensor-onboarding/">中英文网页</a></p>

![sensor-onboarding 展示图](assets/banner.svg)

<p align="center">
  <img alt="Agent Skills 格式就绪" src="https://img.shields.io/badge/Agent_Skills-%E6%A0%BC%E5%BC%8F%E5%B0%B1%E7%BB%AA-D8FF65?style=for-the-badge&labelColor=17231e">
  <img alt="支持跨 Agent 导入" src="https://img.shields.io/badge/Cross--agent-%E5%8F%AF%E5%AF%BC%E5%85%A5-58E5C1?style=for-the-badge&labelColor=17231e">
  <img alt="Python 3.10+" src="https://img.shields.io/badge/Python-3.10%2B-F4F7EE?style=for-the-badge&labelColor=17231e">
  <img alt="MIT 许可证" src="https://img.shields.io/badge/License-MIT-F4F7EE?style=for-the-badge&labelColor=17231e">
</p>

<p align="center">
  <img alt="Claude Code Skill" src="https://img.shields.io/badge/Claude-Skill-9B00A8?style=flat-square&labelColor=555555">
  <img alt="Cursor Compatible" src="https://img.shields.io/badge/Cursor-Compatible-178BC6?style=flat-square&labelColor=555555">
  <img alt="GitHub Copilot Ready" src="https://img.shields.io/badge/Copilot-Ready-65A30D?style=flat-square&labelColor=555555">
  <img alt="Antigravity Ready" src="https://img.shields.io/badge/Antigravity-Ready-ED7838?style=flat-square&labelColor=555555">
  <img alt="Codex Tested" src="https://img.shields.io/badge/Codex-Tested-0D9488?style=flat-square&labelColor=555555">
</p>

# sensor-onboarding

### 让每一条感知反馈，都有据可查。

**一个帮助 Agent 接入具身设备传感器反馈的 Skill。** 它指导使用者盘点设备、导出观测元数据、运行质量检查、做实物核对，并形成可复查的接入记录。结合 [Embodied Feedback Harness](https://github.com/ianhequn/agent-home-robot-hub/blob/main/docs/feedback-harness.md)，它把“传感器接上了”拆成具体问题：*何时采样？使用哪个时钟域和坐标系？单位是什么？标定标识是什么？设备有没有报告异常？*

> **目标可以很大，已验证范围必须清楚。** 我们希望建立一个可复用的传感器与 Agent 之间的可信反馈接口，适用于机器人以及其他具身设备。**Core Edition 目前只检查录制的 JSONL 元数据，验证依据是合成数据和自动化测试。** ROS 2 适配、真机标定和各 Agent 客户端的运行时验证仍待完成。

## 当前开源贡献

| 层次 | 已有内容 |
| --- | --- |
| Agent 流程 | [`SKILL.md`](SKILL.md) 给出可复查的接入步骤，并约束没有证据的能力声明。 |
| 观测契约 | 用 JSONL 记录传感器身份、时间戳、时钟域、坐标系、单位、标定标识和设备状态。 |
| 可执行质量门 | 无第三方依赖的 Python 命令行检查器，输出 JSON 报告和明确退出码。 |
| 可复现起点 | 合成雷达样例和检查器自动化测试。 |

**这是可迁移具身反馈的起点，不是“万能传感器驱动”。** 契约目前接受 `laser_scan`、`imu`、`rgb`、`odometry`、`joint_state` 五种类型标签；接受标签不等于这五类真实数据都有驱动或原始数据适配器。

## 全平台 Agent ready 标识的准确含义

Skill 遵循 [Agent Skills 目录规范](https://agentskills.io/specification)：`sensor-onboarding/` 目录包含有效的 `SKILL.md`。因此，**支持该规范的 Agent 可以导入这份流程**。这不等于已经逐一测试所有 Agent 产品。检查器是独立的 Python 工具；让 Agent 运行它还需要本地仓库和命令执行权限。

| Agent 环境 | 使用方式 | 本项目验证情况 |
| --- | --- | --- |
| Codex | 按其 Skill 机制安装或复制目录。 | 已在隔离项目中使用 GitHub URL 完成 Skills CLI 安装。 |
| Claude Code、Cursor、GitHub Copilot、Antigravity、Windsurf | 按各客户端的 Skill 机制安装或复制目录。 | Skills CLI 本地来源安装目标已通过；未测试运行时自动触发。 |
| 任何能读 Markdown 的 Agent | 把 [`SKILL.md`](SKILL.md) 和[契约](references/observation-contract.md)作为任务上下文。 | 与平台格式无关的手动接入，不宣称自动发现。 |

### 安装

安装 Node.js 22.20 或更高版本后，可运行 [Skills CLI](https://github.com/vercel-labs/skills)：

```bash
npx skills add https://github.com/ianhequn/agent-home-robot-hub --skill sensor-onboarding
```

命令遵循 CLI 的仓库安装用法；**目前尚未逐一验证所有客户端会话**。手动方式也可用：克隆仓库，把完整的 `skills/sensor-onboarding/` 目录复制到 Agent 配置的 Skills 目录，并保留根部的 `SKILL.md`。Skill 内自带[观测契约](references/observation-contract.md)；检查器仍在主仓库中，想让 Agent 执行检查时应保留本地克隆。

```bash
git clone https://github.com/ianhequn/agent-home-robot-hub.git
cd agent-home-robot-hub
python -m feedback_harness validate examples/synthetic_lidar.jsonl \
  --expected-sensor-type laser_scan \
  --expected-frame lidar_scan_link \
  --expected-unit m \
  --max-delay-ms 100 --max-gap-ms 200
```

需要 Python 3.10 或更高版本。这里是**合成数据**；报告通过只能说明检查器在该样例上的行为，不代表物理雷达已验证。

### 给 Agent 的任务示例

```text
使用 sensor-onboarding Skill 评估我的新激光雷达反馈。
先列出缺失的设备信息，再导出一段观测元数据 JSONL，
运行检查器，最后给出有证据的接入记录。
不要把元数据通过当作物理标定正确的证据。
```

预期流程：**确定数据源 → 记录采样与接收时间及其时钟域 → 检查坐标／单位／状态 → 阅读报告 → 用已知实物核对安装方向和标定 → 记录未验证事项。** Skill 不生成或执行运动指令。

## 怎么看报告

检查器输出含 `records`、`sensors`、`passed`、`issues` 的 JSON。退出码 `0` 为本次选择的元数据检查通过，`1` 为发现问题或文件为空，`2` 为参数或文件读取错误。字段与检查逻辑见[随 Skill 安装的契约](references/observation-contract.md)和[项目完整契约](https://github.com/ianhequn/agent-home-robot-hub/blob/main/docs/feedback-harness.md)。

## 版本阶段

| 版本阶段 | 状态 | 内容 |
| --- | --- | --- |
| Core Edition | 已发布 | Skill 流程、元数据契约与检查器、合成样例和测试。 |
| ROS Bridge Edition | 计划中 | 从 Gazebo 和香橙派运行中导出真实 `LaserScan` 元数据，公开通过与失败案例。 |
| Multi-Sensor Edition | 计划中 | 增加 IMU、RGB 适配，测量接入工作量，并测试 Agent 运行时调用。 |

样例中的 `schema_version: "0.1"` 是当前检查器要求的协议字段，不是对外版本阶段名称。

## 项目与许可

本 Skill 在[主仓库](https://github.com/ianhequn/agent-home-robot-hub)开发；[项目总站存档](https://github.com/ianhequn/agent-home-robot-hub/blob/main/docs/project-hub.md)连接七个独立工程仓库。按仓库根目录的 [MIT License](https://github.com/ianhequn/agent-home-robot-hub/blob/main/LICENSE) 开源。展示图和网页为本项目原创，呈现方式参考了 [GSAP AI Skills](https://github.com/greensock/gsap-skills) 的清晰结构。
