# 软件开发指南

[English](DEVELOPMENT.en.md)

## 环境

Python **3.10+**，全部工具只用标准库，无需 KiCad、PDF 库、编译器、设备、标准全文或私有硬件资料。Git 仅用于提交/历史检查；从 ZIP 解压也可进行纯软件检查与测试。

## 先运行实际示例

双击 [软件实验台](../software/demo.html)，或运行：

```sh
python -m software.mcs_demo software/examples/normal_session.json
```

模型、API 和场景约定分别见 [设计说明](../software/ARCHITECTURE.md) 与 [场景格式](../software/SCENARIO_FORMAT.md)。全部为原创教学模型，没有设备连接能力。

## 检查和测试

```sh
python tools/check_repository.py
python -m unittest discover -s tests -v
python tools/build_portal.py --check
```

检查包含公开白名单、文件类型、私有材料特征、链接目标、生成门户同步和 Git 跟踪范围。不执行设备操作，不运行硬件相关生成器，不验证任何充电能力。

## 维护中英文资料与页面

中文文档保留原 `.md` 路径，英文版本使用 `.en.md`。两种语言必须同步技术结论、限制、来源链接和日期；模型 JSON 字段、事件名称、型号和来源 ID 不翻译。

`tools/portal_template.html`、`tools/demo_template.html` 与 `tools/translations.json` 为共用模板和翻译目录，生成中文 `index.html`、英文 `index.en.html` 以及 `software/demo.html`、`software/demo.en.html`。两个实验台共用模型代码，嵌入同一批合成场景。修改公开文档、模板或翻译后运行：

```sh
python tools/build_portal.py
```

生成器只读取显式白名单，不遍历私有目录。四个页面都可以直接打开；资源搜索、分类、阅读按钮、实验台控制和状态提示按所选语言显示。门户切换语言时打开对应文档；实验台切换语言会创建新运行。网页只复制命令，不执行本机命令。

翻译与原文应放在同一 PR。更新市场 JSON 时同步 `_en` 字段，保留共享证据、交付阶段与核对日期；单纯翻译不代表重新核实产品。添加公开页面后更新白名单，并运行生成检查与回归测试。

## 导出独立公开副本

```sh
python tools/export_public.py
```

输出 `dist/mcs-software-public/` 与 `dist/mcs-software-public.zip`。已存在的导出目录若包含不在白名单的文件，工具会停止，不擅自递归删除用户数据。重新导出前应审查并自行备份/移走额外文件。

可直接双击导出目录的 `index.html`；需要 HTTP 时只服务该目录：

```sh
python -m http.server 8000 --bind 127.0.0.1 --directory dist/mcs-software-public
```

浏览本机 `http://127.0.0.1:8000/`。**不要在混合工作目录根部启动默认文件服务器**，否则即使 Git 忽略私有目录，HTTP 仍可能提供私有文件下载。

## 新增公开文件

先确认文件只含可公开软件或原创说明，再加入白名单。不能仅为了让检查通过就把设计文件、标准、旧归档或私有信息列为公开。提交源码、测试和文档变更后重新构建门户，检查导出副本能独立运行。
