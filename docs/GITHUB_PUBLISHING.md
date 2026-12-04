# MCS 软件与资料的 GitHub 提交流程

[English](GITHUB_PUBLISHING.en.md)

公开仓库：[Elsa-is-My-Muse/MCS](https://github.com/Elsa-is-My-Muse/MCS)。在线资料库：[GitHub Pages](https://elsa-is-my-muse.github.io/MCS/)，部署源为 `main` 分支根目录。

本项目公开范围是软件、原创说明、MCS 学习笔记和带来源的市场资料索引。厂商原文以链接呈现，标准原文和私有硬件继续留在本地。范围以 [公开文件白名单](../PUBLIC_FILES.json) 为准。

## 从已有仓库维护

仓库由干净公开副本初始化后，日常可直接在克隆目录修改和提交：

```sh
python tools/build_portal.py
python tools/check_repository.py
python -m unittest discover -s tests -v
```

新增文件时先更新 `PUBLIC_FILES.json`。先检查暂存文件及其真实内容，再提交和推送：

以下命令仅在已核对的干净克隆目录执行：

```sh
git add .
python tools/check_repository.py --staged
git diff --cached --stat
git diff --cached --name-only
git commit -m "docs: update MCS software and source-linked research"
git push
```

## 从本地混合目录创建公开副本

若本机仍有 `local-only/`，先在混合目录执行：

```sh
python tools/build_portal.py
python tools/check_repository.py
python -m unittest discover -s tests -v
python tools/export_public.py
```

仅 `dist/mcs-software-public/` 是干净交付目录。导出器不会提交或上传，也不会复制混合目录的 Git 历史。ZIP 保留为本地交付件，不提交到源码仓库。

在新的干净副本中初始化：

```sh
cd dist/mcs-software-public
git init -b main
python tools/check_repository.py
git add .
python tools/check_repository.py --staged
git commit -m "feat: publish MCS software lab and reference notes"
```

然后为实际创建的 GitHub 仓库设置 `origin`，使用正常 `git push -u origin main`。不强推、不覆盖已有远程历史。如果导出目录已有独立 `.git`，后续导出工具会拒绝覆盖；此时在克隆目录维护或使用新审查目录，保留已有历史。

## 可视化浏览

直接打开 `index.html` 可离线搜索、分类和阅读内嵌文档，`software/demo.html` 为可操作的教学实验台。公开仓库的纯软件根目录也可部署 GitHub Pages；只能服务干净公开副本。

## 资料更新

先更新 [机器可读市场记录](data/mcs_controllers.json)，同步 [厂商对照](MCS_CONTROLLERS.md) 与 [来源记录](MCS_SOURCES.md)。不要把外链文章或 PDF 下载后加入仓库。开发、许可及边界详见 [开发指南](DEVELOPMENT.md)、[第三方说明](../THIRD_PARTY_NOTICES.md) 和 [公开范围](PUBLIC_SCOPE.md)。
