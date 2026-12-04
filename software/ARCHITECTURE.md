# 原创离线模型的设计说明

[English](ARCHITECTURE.en.md)

此文描述本仓库实际实现，不解释 MCS 标准。所有状态、事件和限制均为自定义教学约定。

## 模块分层

```text
JSON 场景 / 浏览器按钮
          |
          v
字段、类型、范围、当前状态检查
          |
          v
Session.apply：单个事件原子更新
          |
          v
snapshot / history / summary
          |
          v
终端 JSON / 页面曲线 / 事件表
```

[Python 源码](mcs_demo.py) 只依赖 `argparse`、`json`、`math`、`dataclasses`、`pathlib` 等标准库。[浏览器版](demo.html) 将界面、模型和三份场景内嵌为单个 HTML，无 CDN、后台、网络请求或本机命令执行。

两端是独立实现，不共享运行时；三份场景和结果结构保持一致。更改一端不能自动证明另一端正确，贡献者需分别运行模型测试与浏览器验证。

## 状态与合法事件

| 当前状态 | 可以执行的事件 |
| --- | --- |
| idle | connect |
| connected | ready、stop、fault |
| ready | start、stop、fault |
| running | tick、stop、fault |
| stopped | reset |
| fault | reset |

- `connect`：进入 connected。
- `ready`：进入 ready；不代表通过任何真实设备检查。
- `start`：读取模拟请求功率，计算有效值，进入 running。
- `tick`：按输入秒数累加模拟时间和能量，只能在 running 中执行。
- `stop`：请求功率与模拟功率置零，进入 stopped。
- `fault`：记录一条人工故障标记，两种功率置零，进入 fault。
- `reset`：清除故障与功率，回到 idle；累计时间和能量保留。

不存在自动超时、握手、物理联锁或隐式状态转换。时间只由 `tick` 增加，连接、就绪、停止和故障事件不消耗模拟时间。

## 计算定义

```text
模拟功率 kW = min(请求功率, 供给上限, 接收上限)
本次增加能量 kWh = 模拟功率 kW × tick 秒数 / 3600
累计能量 = 所有已接受 tick 的增加能量之和
```

开始后功率保持不变，直到停止或故障。本模型没有运行中调功、效率损耗、SOC、电压、电流、温度或电池模型。没有用曲线平滑来伪装实际动态行为。折线只是事件记录的阶梯显示。

所有输入数值必须有限且大于零。功率输入上限为 `1000`，单步时间上限 `3600` 秒，累计运行时间不超过 `86400` 秒，事件最多 `10000` 个；这些只是约束示例输入规模的**软件限制**，不是设备规格或标准阈值。拒绝布尔值被当作数值传入。

## Python API

```python
from software.mcs_demo import Config, Session

session = Session(Config(source_limit_kw=6, receiver_limit_kw=9))
session.apply({"type": "connect"})
session.apply({"type": "ready"})
session.apply({"type": "start", "requested_power_kw": 8})
session.apply({"type": "tick", "seconds": 300})
print(session.snapshot())  # running, 6 kW, 300 seconds, 0.5 kWh
```

- `Config`：冻结配置对象；构造时验证数值。
- `Session.apply(event)`：验证当前事件，成功则追加记录，返回记录浅副本；失败抛出 `DemoError`。
- `Session.snapshot()`：返回当前状态的独立字典。
- `run_scenario(value)`：验证完整场景，返回包含 `config/history/summary` 的 JSON 兼容对象。
- `load_scenario(path)`：读取最多 1 MiB 的 UTF-8 JSON，拒绝重复键和非标准数值。

这些对象服务于单线程、可信教学代码。公开属性与 `history` 是可变内部状态，不是隔离不可信扩展的安全 API；调用方应通过 `apply` 更新，不应直接改写状态。没有线程安全或实时保证。

## 失败语义与不变量

输入和转换验证完成后才更新模型；被拒绝事件不改变状态、计量或记录数量。`stop/fault/reset` 后模拟功率为零。能量与累计时间只增不减，复位后也保留。创建一个新的 `Session` 才开始全新的统计。

CLI 会先在内存中跑完场景，再以独占创建方式写报告。已存在的目标文件不被覆盖。磁盘写入期间遇到外部故障仍可能留下不完整新文件；本项目不承诺文件事务或崩溃恢复。

## 如何继续开发而不泄露硬件

可以增加纯软件边界校验、合成场景、结果比较和界面可访问性；更改状态语义应同步两端实现、格式文档和测试。不要加入真实引脚、私有接口表、设备地址、证书私钥或标准原文。未来若实现真实协议适配，必须作为单独经过权利与安全审查的工作，不能把本模型直接改名当作量产软件。
