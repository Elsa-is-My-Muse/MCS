#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Generate the software-only offline portal from explicitly approved files."""
from __future__ import annotations
import argparse
import html
import json
import posixpath
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit
from public_scope import ROOT, load_public_paths, public_text, ScopeError

RESOURCES = [
 {'category': 'docs',
  'title': 'MCS 入门与软件学习路线',
  'description': '分清 MCS、SECC、EVCC 与软件边界，从离线模型继续阅读真实产品资料。',
  'tags': 'MCS 兆瓦 SECC EVCC 入门 学习',
  'links': [{'label': 'MCS 入门', 'path': 'docs/MCS_OVERVIEW.md'}]},
 {'category': 'docs',
  'title': 'MCS SECC / EVCC 厂商资料',
  'description': '2026-12-04 核对：吉瓦特、ADVANTICS、Vector 等；角色、交付状态和凯迈等待核实线索分开记录。',
  'tags': 'MCS 厂商 吉瓦特 凯迈 SECC EVCC 市场 选型',
  'links': [{'label': '厂商对照', 'path': 'docs/MCS_CONTROLLERS.md'},
            {'label': '结构化记录', 'path': 'docs/data/mcs_controllers.json'}]},
 {'category': 'docs',
  'title': '厂商原文入口与来源记录',
  'description': '17 项来源；原创摘要与外链，不附标准、图纸或公众号全文。',
  'tags': '来源 微信 公众号 链接 证据',
  'links': [{'label': '来源与更新方法', 'path': 'docs/MCS_SOURCES.md'}]},
 {'category': 'software',
  'title': '先运行：可视化离线实验台',
  'description': '可点击操作，不只是文档。逐步回放、手动事件、状态、模拟功率曲线与事件表。',
  'tags': 'demo 仿真 模拟 可视化 浏览器 状态机',
  'links': [{'label': '打开实验台', 'path': 'software/demo.html'},
            {'label': '十分钟上手', 'path': 'software/QUICKSTART.md'}]},
 {'category': 'software',
  'title': '可运行的 Python 源码',
  'description': '标准库实现：严格输入验证、确定性事件模型、模拟计量与 JSON 命令行报告。',
  'tags': '源码 code python API CLI',
  'links': [{'label': '源码文件', 'path': 'software/mcs_demo.py'},
            {'label': 'API 与设计说明', 'path': 'software/ARCHITECTURE.md'}]},
 {'category': 'software',
  'title': '三种可复现场景',
  'description': '正常、限功率、故障恢复，全部为原创虚构数据。提供实际输入与参考最终结果。',
  'tags': 'JSON 示例 samples 故障 恢复',
  'links': [{'label': '输入格式与场景', 'path': 'software/SCENARIO_FORMAT.md'},
            {'label': '参考结果 JSON', 'path': 'software/examples/expected_results.json'}]},
 {'category': 'software',
  'title': '理解状态机与计算',
  'description': '6 个自定义教学状态、7 类事件、功率取最小值、能量累计和失败原子性。',
  'tags': '架构 architecture 状态机 energy',
  'links': [{'label': '设计说明', 'path': 'software/ARCHITECTURE.md'}]},
 {'category': 'software',
  'title': '测试与已知限制',
  'description': '模型、数值与时间边界、故障恢复、JSON 输入和命令行回归；不是协议认证。',
  'tags': 'unittest regression test 单元测试',
  'links': [{'label': '测试说明', 'path': 'software/TESTING.md'},
            {'label': '测试源码', 'path': 'tests/test_mcs_demo.py'}]},
 {'category': 'docs',
  'title': '真实盘点：有什么、缺什么',
  'description': '上一版以发布工具为主；本次补充独立教学示例。仍然没有真实充电固件、协议栈或设备连接。',
  'links': [{'label': '真实资料盘点', 'path': 'docs/SOFTWARE_INVENTORY.md'},
            {'label': '软件目录', 'path': 'software/README.md'}]},
 {'category': 'docs',
  'title': '完整软件资料导航',
  'description': '按上手、设计、输入输出、测试、维护组织阅读，不用在规范文件里寻找软件内容。',
  'links': [{'label': '全部资料入口', 'path': 'docs/README.md'}]},
 {'category': 'software',
  'title': '维护工具：检查与干净导出',
  'description': '显式公开清单驱动检查、门户生成与独立副本导出；不读取私有设计。',
  'links': [{'label': '开发指南', 'path': 'docs/DEVELOPMENT.md'}, {'label': '公开白名单', 'path': 'PUBLIC_FILES.json'}]},
 {'category': 'docs',
  'title': '运行结果与交付记录',
  'description': '区分先前工具验证与本次软件验证，记录实际执行结果与尚未完成项。',
  'links': [{'label': '交付记录', 'path': 'docs/DELIVERY_REPORT.md'}]},
 {'category': 'project',
  'title': 'GitHub 仅软件发布',
  'description': '只提交干净导出目录；硬件、标准全文、旧混合资料继续不公开。',
  'links': [{'label': '发布步骤', 'path': 'docs/GITHUB_PUBLISHING.md'},
            {'label': '公开范围', 'path': 'docs/PUBLIC_SCOPE.md'}]},
 {'category': 'project',
  'title': '贡献与软件路线图',
  'description': '优先可复现软件改进；不把教学模拟器包装成完整充电实现。',
  'links': [{'label': '贡献指南', 'path': 'CONTRIBUTING.md'}, {'label': '路线图', 'path': 'ROADMAP.md'}]},
 {'category': 'project',
  'title': '许可、安全与真实边界',
  'description': 'MIT 软件与 CC-BY-4.0 原创说明仅覆盖公开文件，不授权私有资料或实际设备应用。',
  'links': [{'label': '许可范围', 'path': 'LICENSES/README.md'}, {'label': '安全限制', 'path': 'SAFETY.md'}]}]


def resolve_link(source: str, target: str) -> str:
    target = target.strip()
    parts = urlsplit(target)
    if parts.scheme or parts.netloc:
        return target if parts.scheme in ("https", "http", "mailto") else "#"
    if target.startswith("#"):
        return source + target
    path = posixpath.normpath(posixpath.join(posixpath.dirname(source), unquote(parts.path)))
    if path.startswith("../") or path.startswith("/"):
        return "#"
    return path + ("#" + parts.fragment if parts.fragment else "")


def render_markdown(text: str, source: str, known_documents: set[str]) -> str:
    """Safe, deliberately small renderer for the Markdown constructs used here."""
    def inline(value: str) -> str:
        tokens: list[str] = []
        pattern = re.compile(r"(!?\[([^\]]*)\]\(([^)]+)\)|`([^`]+)`|<(https?://[^>]+)>)")
        def store(match: re.Match) -> str:
            if match.group(4) is not None:
                rendered = "<code>" + html.escape(match.group(4)) + "</code>"
            elif match.group(5) is not None:
                href = html.escape(match.group(5), quote=True)
                rendered = f'<a href="{href}" rel="noopener noreferrer">{href}</a>'
            else:
                href = resolve_link(source, match.group(3))
                escaped = html.escape(href, quote=True)
                label = html.escape(match.group(2))
                if match.group(1).startswith("!"):
                    rendered = f'<img src="{escaped}" alt="{label}" loading="lazy">'
                else:
                    base = href.split("#", 1)[0]
                    data = f' data-doc="{html.escape(base, quote=True)}"' if base in known_documents else ""
                    rendered = f'<a href="{escaped}"{data}>{label}</a>'
            tokens.append(rendered)
            return f"\x00{len(tokens)-1}\x00"
        value = html.escape(pattern.sub(store, value))
        value = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", value)
        value = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", value)
        return re.sub(r"\x00(\d+)\x00", lambda m: tokens[int(m.group(1))], value)

    lines = text.splitlines()
    out: list[str] = []
    paragraph: list[str] = []
    list_kind = None
    index = 0
    def flush() -> None:
        nonlocal list_kind
        if paragraph:
            out.append("<p>" + "<br>".join(inline(line) for line in paragraph) + "</p>")
            paragraph.clear()
        if list_kind:
            out.append(f"</{list_kind}>")
            list_kind = None
    while index < len(lines):
        line = lines[index].strip()
        if line.startswith("<!--"):
            flush()
            while "-->" not in line and index + 1 < len(lines):
                index += 1
                line = lines[index]
            index += 1
            continue
        if line.startswith("```"):
            flush()
            code = []
            index += 1
            while index < len(lines) and not lines[index].strip().startswith("```"):
                code.append(lines[index])
                index += 1
            out.append("<pre><code>" + html.escape("\n".join(code)) + "</code></pre>")
        elif not line:
            flush()
        elif re.match(r"^#{1,6}\s", line):
            flush()
            heading = re.match(r"^(#{1,6})\s+(.*)", line)
            level, label = len(heading.group(1)), heading.group(2)
            anchor = re.sub(r"[^\w\-\s]", "", label).lower().replace(" ", "-")
            out.append(f'<h{level} id="{html.escape(anchor, quote=True)}">{inline(label)}</h{level}>')
        elif line.startswith("|") and index + 1 < len(lines) and re.match(r"^\|?[\s:|\-]+\|?$", lines[index + 1].strip()):
            flush()
            cells = lambda s: [x.strip() for x in s.strip().strip("|").split("|")]
            header = cells(line)
            out.append("<table><thead><tr>" + "".join("<th>" + inline(x) + "</th>" for x in header) + "</tr></thead><tbody>")
            index += 2
            while index < len(lines) and lines[index].strip().startswith("|"):
                out.append("<tr>" + "".join("<td>" + inline(x) + "</td>" for x in cells(lines[index])) + "</tr>")
                index += 1
            out.append("</tbody></table>")
            continue
        elif re.match(r"^([-*_])\1{2,}$", line):
            flush()
            out.append("<hr>")
        elif line.startswith(">"):
            flush()
            out.append("<blockquote>" + inline(line.lstrip("> ")) + "</blockquote>")
        elif re.match(r"^[-*]\s|^\d+\.\s", line):
            if paragraph:
                flush()
            kind = "ol" if re.match(r"^\d+\.", line) else "ul"
            if list_kind != kind:
                flush()
                out.append(f"<{kind}>")
                list_kind = kind
            label = re.sub(r"^(?:[-*]|\d+\.)\s+", "", line)
            checkbox = re.match(r"^\[([ xX])\]\s*(.*)", label)
            if checkbox:
                checked = ' checked' if checkbox.group(1).lower() == 'x' else ''
                out.append(f'<li><input type="checkbox" disabled{checked}> ' + inline(checkbox.group(2)) + "</li>")
            else:
                out.append("<li>" + inline(label) + "</li>")
        else:
            if list_kind:
                flush()
            paragraph.append(line)
        index += 1
    flush()
    return "\n".join(out)



def build_html(root: Path = ROOT) -> str:
    paths = load_public_paths(root)
    known = {p for p in paths if p.endswith('.md')} | {'LICENSE'}
    documents = {}
    for relative in sorted(known):
        text = public_text(root, relative, paths)
        title = next((line.lstrip('# ') for line in text.splitlines() if line.startswith('# ')), relative)
        body = '<pre>' + html.escape(text) + '</pre>' if relative == 'LICENSE' else render_markdown(text, relative, known)
        documents[relative] = {'title': title, 'html': body}
    for resource in RESOURCES:
        for link in resource['links']:
            if link['path'] not in paths:
                raise ScopeError('Portal link is not public: ' + link['path'])
    payload = json.dumps({'schema_version':1,'visibility':'software-only','resources':RESOURCES,'documents':documents},ensure_ascii=False,separators=(',',':'))
    payload = payload.replace('<', chr(92)+'u003c').replace('>', chr(92)+'u003e').replace('&', chr(92)+'u0026')
    return public_text(root,'tools/portal_template.html',paths).replace('__PUBLIC_COUNT__',str(len(paths))).replace('__PORTAL_DATA__',payload)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args = parser.parse_args()
    expected=build_html()
    if args.check:
        if public_text(ROOT,'index.html') != expected:
            print('FAIL: stale software portal; run python tools/build_portal.py')
            return 1
        print('PASS: public software portal is current')
    else:
        (ROOT/'index.html').write_text(expected,encoding='utf-8',newline='\n')
        print(f'WROTE software-only index.html ({len(expected.encode("utf-8")):,} bytes)')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
