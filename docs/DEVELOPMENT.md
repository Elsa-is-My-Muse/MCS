# 软件开发指南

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

## 维护可视化门户

编辑公开 Markdown 或 `tools/portal_template.html` 后运行：

```sh
python tools/build_portal.py
```

生成器只从 `PUBLIC_FILES.json` 的文档条目读取，不遍历私有目录。输出根目录 `index.html` 可直接双击打开，无 CDN、后台、登录或联网要求。网页支持分类、搜索、文档切换和命令复制，**不运行本机命令**。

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
