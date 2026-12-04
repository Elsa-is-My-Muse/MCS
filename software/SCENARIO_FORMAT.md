# 场景与运行结果格式 v1

[English](SCENARIO_FORMAT.en.md)

本格式由本项目原创，用于离线教学；不是标准报文或设备协议。

## 输入外层

```json
{
  "schema_version": 1,
  "name": "my-offline-demo",
  "config": {"source_limit_kw": 6, "receiver_limit_kw": 9},
  "events": [
    {"type": "connect"},
    {"type": "ready"},
    {"type": "start", "requested_power_kw": 8},
    {"type": "tick", "seconds": 300},
    {"type": "stop"}
  ]
}
```

| 字段 | 类型 | 约束 |
| --- | --- | --- |
| schema_version | 整数 | 必须为 1；Python 拒绝 `true` 和 `1.0` |
| name | 字符串 | 1 至 120 个字符，不能仅为空白 |
| config | 对象，可省略 | 仅允许 source_limit_kw 与 receiver_limit_kw |
| events | 数组 | 1 至 10000 个事件；按顺序执行 |

供给上限默认 `12` kW，接收上限默认 `9` kW。它们与请求功率都必须是有限数值，范围 `(0, 1000]`；不接受字符串、布尔值、null、NaN 或 Infinity。所有功率都是虚构模拟输入，没有设备含义。

不接受未知外层字段、配置字段或事件字段。输入为 UTF-8 JSON，可有 UTF-8 BOM；CLI 输入最多 1 MiB，拒绝重复键、非法编码和非标准常量。浏览器不导入任意用户 JSON，只使用内嵌场景与表单；JavaScript 解析数字后不能区分 JSON 文本中的 `1` 与 `1.0`，因此两端不是逐字节等价的通用 JSON 验证器。

## 事件对象

| type | 额外必填字段 | 规则 |
| --- | --- | --- |
| connect | 无 | 仅 idle |
| ready | 无 | 仅 connected |
| start | requested_power_kw | 仅 ready；计算模拟功率 |
| tick | seconds | 仅 running；有限数值，范围 `(0, 3600]` |
| stop | 无 | connected、ready 或 running |
| fault | reason | connected、ready 或 running；非空白字符串，最多 120 字符 |
| reset | 无 | stopped 或 fault |

累计时间最多 `86400` 秒。超限、非法转换和类型错误都会拒绝当前事件；不会静默修正为零或跳过。已接受事件在模型中保留；`run_scenario` 抛错时不返回半份报告，也不会写 CLI 输出文件。

## 输出外层与记录

```text
schema_version: 1
model: fictional-offline-session-v1
name: 输入场景名
notice: 教学与非设备控制提示
config: 本次生效的完整配置
history: 所有已接受事件的记录数组
summary: 最终状态快照
```

每条 history 记录包含序号 `index`（从 1 开始）、事件类型 `event`、前置状态 `previous_state`，以及以下快照字段：

| 字段 | 含义 |
| --- | --- |
| state | 当前模型状态 |
| requested_power_kw | 最近一次 start 的请求；stop、fault、reset 后为 0 |
| actual_power_kw | 有效模拟功率；不是实际设备测量值 |
| elapsed_seconds | 已接受 tick 的累计秒数，复位不清零 |
| energy_kwh | 已接受 tick 的能量累计，复位不清零 |
| fault_reason | 故障文本；reset 清除 |

运行报告没有时钟时间戳或随机数；相同输入得到确定的模型结果。浮点文本的末位与显示格式不作为跨语言逐字节一致性保证。比较数值时使用容差。

## 三个可复现样例

- [正常运行](examples/normal_session.json)：8 kW，两个 60 秒 tick，停止。
- [功率限制](examples/power_limited.json)：请求 8 kW，供给上限 6 kW，推进 300 秒，停止。
- [故障恢复](examples/fault_recovery.json)：先以 8 kW 运行 30 秒，故障并复位，再以 4 kW 运行 60 秒，停止。
- [参考结果](examples/expected_results.json)：三个样例的最终 summary，仅用于对照，不可作为场景输入。

场景不强制以 stopped 结束。模型在 connected 或 running 结束也可成功返回；必须自行检查 summary.state，不能把程序退出码当作真实设备安全判断。
