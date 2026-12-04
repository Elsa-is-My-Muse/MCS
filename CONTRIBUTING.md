# 软件贡献指南

[English](CONTRIBUTING.en.md)

本仓库只接收可公开的原创离线软件、维护工具、合成场景、测试和软件说明。请先看 [公开范围](docs/PUBLIC_SCOPE.md)、[软件边界](software/README.md) 和 [许可](LICENSES/README.md)。

1. 用 Issue 说明问题、影响、复现步骤和预期行为；不要附硬件、标准、客户资料或秘密信息。
2. 一次 PR 聚焦一个软件问题，注明实际执行的测试和未覆盖范围。
3. 修改 Markdown 后运行 `python tools/build_portal.py`，同时提交生成门户。
4. 新文件须经权利和保密审查后才加入 `PUBLIC_FILES.json`；白名单不能替代审查。
5. 禁止提交图纸、BOM、引脚映射、供电/电路参数、原理图生成器或标准全文/截图。
6. 不得把主机工具测试称为固件、充电能力或硬件合规证据。

```sh
python tools/build_portal.py --check
python tools/check_repository.py
python -m unittest discover -s tests -v
```

原创软件/配置按 MIT、原创公开文档按 CC-BY-4.0 贡献；第三方材料需先审查许可。提交者保留自己的著作权并确认有权公开贡献。讨论尊重参与者隐私。
