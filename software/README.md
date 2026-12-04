# 可运行的软件与学习资料

[English](README.en.md)

这里公开两类实际能运行的代码：**原创离线教学模型**与**项目维护工具**。没有目标板固件、完整 MCS 协议栈、板级驱动或设备操作。

## 先体验，再读源码

1. 双击 [离线软件实验台](demo.html)，点击“回放整个场景”。不需要 Python、服务器或联网。
2. 切换正常、限功率、故障恢复三种示例；也可以手动执行连接、就绪、开始、推进时间、停止、模拟故障和复位。
3. 看状态变化、功率曲线、累计能量和逐事件日志，再对照 [快速上手](QUICKSTART.md)。
4. 阅读 [设计说明](ARCHITECTURE.md)、[场景格式](SCENARIO_FORMAT.md) 和 [测试说明](TESTING.md)，修改自己的纯软件示例。

## 命令行版

在仓库根目录，使用 Python 3.10+：

```sh
python -m software.mcs_demo
python -m software.mcs_demo software/examples/power_limited.json
python -m software.mcs_demo software/examples/fault_recovery.json
python -m unittest discover -s tests -v
```

只用标准库，不读取私有目录，也不连接串口、CAN、网卡或真实设备。源码见 [mcs_demo.py](mcs_demo.py)。浏览器版和 Python 版提供相同的场景与结果结构；计算始终留在本机内存中。

## 文件怎么用

| 文件 | 作用 |
| --- | --- |
| [demo.html](demo.html) | 双击可用的完整离线交互实验台 |
| [mcs_demo.py](mcs_demo.py) | 状态机、输入验证、计量与命令行入口 |
| [normal_session.json](examples/normal_session.json) | 完整正常流程 |
| [power_limited.json](examples/power_limited.json) | 请求高于模拟供给上限 |
| [fault_recovery.json](examples/fault_recovery.json) | 运行中故障、复位与重新运行 |
| [expected_results.json](examples/expected_results.json) | 三份示例的参考最终结果，不是场景输入 |
| [test_mcs_demo.py](../tests/test_mcs_demo.py) | 模型和命令行的可复现测试 |

项目维护工具见 [开发指南](../docs/DEVELOPMENT.md)。之前为什么缺少业务内容，见 [真实资料盘点](../docs/SOFTWARE_INVENTORY.md)。

## 必须知道的边界

这套模型是本次新增的原创示例，不是从现有硬件固件整理出的实现。状态和事件是自定义教学约定，不描述真实 MCS 过程，不包含标准报文或标准时序。所有参数只是虚构数据。故障和停止不具备真实保护功能。详见 [安全边界](../SAFETY.md)。
