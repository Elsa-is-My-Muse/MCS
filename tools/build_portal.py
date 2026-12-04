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

LANGUAGES = ("zh", "en")


def language_data(root: Path, language: str) -> dict:
    if language not in LANGUAGES:
        raise ScopeError("Unsupported language: " + language)
    catalogue = json.loads(public_text(root, "tools/translations.json"))
    if catalogue.get("schema_version") != 1:
        raise ScopeError("Unsupported translation catalogue")
    return catalogue["languages"][language]


# Preserve the original public API for scripts inspecting Chinese resource cards.
RESOURCES = language_data(ROOT, "zh")["resources"]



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



def localized_path(path: str, language: str, paths: list[str]) -> str:
    if language == "en":
        if path.endswith(".md") and not path.endswith(".en.md"):
            translated = path[:-3] + ".en.md"
            if translated in paths:
                return translated
        if path in {"index.html", "software/demo.html"}:
            return path[:-5] + ".en.html"
    return path


def language_documents(paths: list[str], language: str) -> set[str]:
    documents = {p for p in paths if p.endswith(".md")}
    if language == "zh":
        return {p for p in documents if not p.endswith(".en.md")} | {"LICENSE"}
    return {p for p in documents if p.endswith(".en.md") or p[:-3] + ".en.md" not in documents} | {"LICENSE"}


def script_json(value: object) -> str:
    # JSON stays inside its script container even when document text includes HTML.
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")


def render_template(root: Path, path: str, language: str, values: dict[str, str]) -> str:
    paths = load_public_paths(root)
    data = language_data(root, language)
    other = "en" if language == "zh" else "zh"
    section = "portal_text" if "portal" in path else "demo_text"
    replacements = {key: html.escape(value.replace("__PUBLIC_COUNT__", str(len(paths))), quote=True) for key, value in data[section].items()}
    replacements.update({"LANG": data["lang"], "OTHER_LANG": language_data(root, other)["lang"],
                         "OTHER_LABEL": data["other_label"], "PUBLIC_COUNT": str(len(paths)),
                         "OTHER_PORTAL": "index.en.html" if other == "en" else "index.html",
                         "OTHER_DEMO": "demo.en.html" if other == "en" else "demo.html"})
    replacements.update(values)
    template = public_text(root, path, paths)
    # These are template attributes only; embedded JSON and source documents are untouched.
    def translate_attribute(match: re.Match) -> str:
        key, target = match.groups()
        if key == "href" and path.endswith("demo_template.html"):
            base = "software/" + target if not target.startswith("../") else target[3:]
            translated = localized_path(base, language, paths)
            translated = translated.removeprefix("software/") if not target.startswith("../") else "../" + translated
        else:
            translated = localized_path(target, language, paths)
        return f'{key}="{translated}"'
    template = re.sub(r'(href|data-doc)="([^"]+)"', translate_attribute, template)
    def substitute(match: re.Match) -> str:
        key = match.group(1)
        if key not in replacements:
            raise ScopeError("Missing translation token: " + key)
        return replacements[key]
    return re.sub(r"__([A-Z][A-Z0-9_]*)__", substitute, template)


def build_html(root: Path = ROOT, language: str = "zh") -> str:
    paths = load_public_paths(root)
    data = language_data(root, language)
    known = language_documents(paths, language)
    other = "en" if language == "zh" else "zh"
    other_known = language_documents(paths, other)
    all_known = known | other_known
    documents = {}
    for relative in sorted(known):
        text = public_text(root, relative, paths)
        title = next((line.lstrip("# ") for line in text.splitlines() if line.startswith("# ")), relative)
        body = "<pre>" + html.escape(text) + "</pre>" if relative == "LICENSE" else render_markdown(text, relative, all_known)
        documents[relative] = {"title": title, "html": body}
    resources = json.loads(json.dumps(data["resources"]))
    for resource in resources:
        for link in resource["links"]:
            link["path"] = localized_path(link["path"], language, paths)
            if link["path"] not in paths:
                raise ScopeError("Portal link is not public: " + link["path"])
    counterparts = {}
    for path in sorted(known):
        candidate = localized_path(path, "en", paths) if language == "zh" else path.replace(".en.md", ".md")
        if candidate in other_known:
            counterparts[path] = candidate
    payload = {"schema_version": 1, "visibility": "software-only", "language": language,
               "resources": resources, "documents": documents, "ui": data["portal_ui"],
               "other_portal": "index.en.html" if other == "en" else "index.html",
               "other_documents": sorted(other_known), "counterparts": counterparts,
               "default_document": localized_path("software/QUICKSTART.md", language, paths)}
    return render_template(root, "tools/portal_template.html", language, {"PORTAL_DATA": script_json(payload)})


def build_demo_html(root: Path = ROOT, language: str = "zh") -> str:
    paths = load_public_paths(root)
    scenarios = {name: json.loads(public_text(root, f"software/examples/{name}.json", paths))
                 for name in ("normal_session", "power_limited", "fault_recovery")}
    return render_template(root, "tools/demo_template.html", language,
                           {"DEMO_SCENARIOS": script_json(scenarios),
                            "DEMO_UI": script_json(language_data(root, language)["demo_ui"])})


def generated_pages(root: Path = ROOT) -> dict[str, str]:
    return {"index.html": build_html(root, "zh"), "index.en.html": build_html(root, "en"),
            "software/demo.html": build_demo_html(root, "zh"),
            "software/demo.en.html": build_demo_html(root, "en")}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    pages = generated_pages()
    if args.check:
        stale = [path for path, expected in pages.items() if public_text(ROOT, path) != expected]
        if stale:
            print("FAIL: stale bilingual pages: " + ", ".join(stale) + "; run python tools/build_portal.py")
            return 1
        print("PASS: both portals and both labs are current")
    else:
        for path, expected in pages.items():
            (ROOT / path).write_text(expected, encoding="utf-8", newline="\n")
            print(f"WROTE {path} ({len(expected.encode('utf-8')):,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
