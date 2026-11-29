# Embodied Feedback Harness · Core Edition

**当前贡献：**一个零第三方依赖的反馈元数据检查器，以及配套的 [`sensor-onboarding` Skill](../skills/sensor-onboarding/SKILL.md)。代码已开源；目前只用合成 JSONL 和自动化测试验证，ROS 2 仿真／真机适配仍待实现。

## 它解决的具体问题

传感器能发布消息，不等于上层能安全理解。Agent 需要知道观测来自哪里、何时采样、属于哪个坐标系、使用什么单位、是否过期，以及设备是否报告异常。本工具把这些条件变成机器可检查的质量门。它不处理原始图像、扫描或点云，也不发控制指令。

```text
设备或仿真 → 原有数据通道（ROS 2 / SDK / 文件）
            ↘ 元数据记录 JSONL → Feedback Harness 检查 → 报告
                                                ↘ 后续：已验证的观测接口 → Agent / Skill
```

## 运行

要求 Python 3.10 或更新版本。在本仓库根目录执行：

```bash
python -m feedback_harness validate examples/synthetic_lidar.jsonl \
  --expected-sensor-type laser_scan \
  --expected-frame lidar_scan_link \
  --expected-unit m \
  --max-delay-ms 100 --max-gap-ms 200

python -m unittest discover -s tests -v
```

检查器打印 JSON 报告。退出码 `0` 表示全部通过，`1` 表示记录存在问题或文件为空，`2` 表示参数或文件读取错误。样例数据是**合成数据**，不是一次真机测试。

## Core Edition 观测契约

每行一个 JSON 对象，必填字段如下：

| 字段 | 含义 |
| --- | --- |
| `schema_version` | 固定为 `0.1` |
| `sensor_id`、`sensor_type` | 设备实例和类型；目前接受 `laser_scan`、`imu`、`rgb`、`odometry`、`joint_state` |
| `sample_time_ns`、`receive_time_ns` | 非负整数纳秒时间戳 |
| `sample_clock_id`、`receive_clock_id` | 两个时间戳各自的时钟域；不一致时拒绝计算延迟 |
| `frame_id`、`unit` | 坐标系和数值单位；可通过命令行指定期望值 |
| `calibration_id` | 标定或仿真模型版本标识；**存在标识不代表标定正确** |
| `device_status` | 首版要求为 `ok`；其他值会报告问题 |

报告检查结构、时钟域、接收顺序、传输延迟、同一设备采样时间单调性、可选采样间隔及期望坐标／单位。不同设备各自维护采样顺序。延迟阈值是调用时给出的检查参数，不是项目测得的性能指标。

## 明确的边界与下一步

- 当前没有 ROS 2 `LaserScan`/`Imu` 适配器、bag 导出、TF 查询、相机内外参计算或硬件标定验证。
- 第一条工程闭环：从 `ChassisNav_02_u22_wsl` 仿真和香橙派真机各导出一段二维雷达元数据，使用同一检查命令出报告；公开设备条件、失败案例和原始运行记录。
- 第二步再接 IMU／轮速和 RGB，并比较新增设备的适配工作量。只有跨来源重复验证后，才描述为“可迁移”或“通用”。

## 开源方式

`feedback_harness/`、`examples/`、`tests/` 和 `skills/sensor-onboarding/` 与总站一同按仓库根目录的 MIT License 开源。欢迎提交新的适配器或故障样例；提交时附数据来源、时钟和坐标说明、运行命令与预期报告。不要上传带个人信息或设备密钥的原始记录。
