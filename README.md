# MCS Software & Reference Library

[English](README.en.md)

**MCS 软件学习、离线实验台与带来源的 SECC / EVCC 市场资料。** 只公开软件、合成示例、原创摘要及链接；硬件设计、标准全文与未经授权的厂商附件继续留在本地。

[在线可视化资料库](https://elsa-is-my-muse.github.io/MCS/) · [GitHub 仓库](https://github.com/Elsa-is-My-Muse/MCS) · [离线首页](index.html) · [十分钟上手](software/QUICKSTART.md)

## 中英文入口

[中文门户](index.html) / [English portal](index.en.html) · [中文实验台](software/demo.html) / [English lab](software/demo.en.html)。全部 22 组主要文档都有英文配套，门户切换语言会打开对应文档。两种实验台共用模型与合成场景，报告 JSON 字段不随语言变化。

## 这个项目现在有什么用

不只是提交规范：你可以用浏览器逐步操作一个原创离线事件模型，观察状态、模拟功率、能量与日志；也可以用 Python 运行同样的三份场景，阅读源码、改写合成输入、运行测试。它为后来者提供一个**能跑、可复现、边界明确的软件学习起点**。

这不是现成 MCS 充电固件，也不是协议实现。新增的模型是独立编写的教学示例，不是从私有硬件工程恢复出的业务代码。真实 EVCC/SECC 固件、驱动、报文编解码、设备通信和整机控制仍然没有提供。见 [真实资料盘点](docs/SOFTWARE_INVENTORY.md)。

## MCS 资料入口

| 内容 | 入口 |
| --- | --- |
| MCS、SECC / EVCC 与软件学习路线 | [MCS 入门](docs/MCS_OVERVIEW.md) |
| 桩端 / 车端产品、交付阶段和待核实线索 | [厂商对照](docs/MCS_CONTROLLERS.md) |
| 原文入口、公众号核实情况与更新方法 | [来源记录](docs/MCS_SOURCES.md) |
| 14 条产品 / 厂商线索与 17 项来源 | [机器可读 JSON](docs/data/mcs_controllers.json) |

市场资料核对日期为 **2026-12-04**。吉瓦特 TransX-SE-MCS 已有官网专用型号证据；凯迈暂保留待核实。厂商声明、预订、预量产和量产公告分别记录，所有商业设备均未由本项目独立实测。

## 一分钟看到结果

**不用安装：** 双击 [software/demo.html](software/demo.html)，点击“回放整个场景”。支持逐步回放、正常 / 限功率 / 故障恢复预设、手动事件、曲线、事件表与可复制 JSON。

**Python 3.10+，无需第三方包：**

```sh
python -m software.mcs_demo
python -m software.mcs_demo software/examples/power_limited.json
python -m unittest discover -s tests -v
```

正常示例得到 `stopped / 120 秒 / 0.2666666667 kWh`；限功率示例为 `stopped / 300 秒 / 0.5 kWh`。全部为虚构模拟数据，不能用于设备配置、计费或安全决策。

## 真正值得先看的资料

| 内容 | 入口 |
| --- | --- |
| 可运行源码与 API | [Python 模型](software/mcs_demo.py)、[设计说明](software/ARCHITECTURE.md) |
| 可视化操作 | [离线实验台](software/demo.html)、[使用教程](software/QUICKSTART.md) |
| 输入与输出样例 | [场景格式](software/SCENARIO_FORMAT.md)、[参考结果](software/examples/expected_results.json) |
| 回归测试与边界 | [测试说明](software/TESTING.md)、[测试源码](tests/test_mcs_demo.py) |
| 项目维护 | [开发指南](docs/DEVELOPMENT.md)、[发布白名单](PUBLIC_FILES.json) |
| 全部文档 | [资料导航](docs/README.md) |

模拟状态和限制均为本项目自定义，不复现标准报文、标准时序或具体私有硬件参数。停止与故障只改变内存中的值，不能切断真实功率。

## 干净发布到 GitHub

仓库还包含离线文档门户、公开白名单检查与纯软件导出工具：

```sh
python tools/build_portal.py
python tools/check_repository.py
python tools/export_public.py
```

**只从 `dist/mcs-software-public/` 干净目录创建或上传仓库，不要上传整个本地 MCS 文件夹。** 操作见 [发布指南](docs/GITHUB_PUBLISHING.md)。不要在混合工作目录根部启动文件服务器。

## 公开与私有边界

公开源码、测试、合成 JSON、离线页面和原创文档由 [PUBLIC_FILES.json](PUBLIC_FILES.json) 显式列出。原理图、PCB、BOM、引脚与接口派生数据、硬件生成器、标准全文、旧混合门户均不发布。私有原件继续保存在本地 `local-only/`，公共许可不授予其任何权利。

原创公开软件与配置采用 [MIT](LICENSE)，原创说明文档采用 [CC-BY-4.0](LICENSES/CC-BY-4.0.txt)。贡献前阅读 [贡献指南](CONTRIBUTING.md)、[安全边界](SAFETY.md) 与 [公开范围](docs/PUBLIC_SCOPE.md)。自动检查不能替代人工版权、保密和许可审查。
