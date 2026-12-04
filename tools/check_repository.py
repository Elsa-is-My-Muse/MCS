#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Check only public software, never depend on or read private design materials."""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

from public_scope import (ROOT, PRIVATE_DIRECTORIES, ScopeError, content_problems,
                          load_public_paths, policy_problem, public_text)


def git_bytes(root: Path, *args: str) -> bytes | None:
    try:
        result = subprocess.run(["git", "-c", "core.quotepath=false", *args], cwd=root, capture_output=True)
    except FileNotFoundError:
        return None
    return result.stdout if result.returncode == 0 else None


def publication_files(root: Path) -> tuple[list[str], str]:
    result = git_bytes(root, "ls-files", "-z", "--cached", "--others", "--exclude-standard")
    if result is not None:
        return sorted({p for p in result.decode("utf-8").split("\0") if p}), "Git tracked + unignored files"
    paths = []
    for folder, directories, files in os.walk(root):
        directories[:] = [d for d in directories if d.lower() not in PRIVATE_DIRECTORIES and d not in {".idea", ".vscode"}]
        for name in files:
            paths.append((Path(folder) / name).relative_to(root).as_posix())
    return sorted(paths), "public filesystem fallback; no Git history/index available"


def markdown_links(text: str) -> list[str]:
    text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    text = re.sub(r"`[^`]*`", "", text)
    return re.findall(r"!?\[[^\]]*\]\(([^)]+)\)", text)


class HTMLLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in {"href", "src"} and value:
                self.links.append(value)


def link_problem(root: Path, source: str, target: str, allowed: set[str]) -> str | None:
    target = target.strip().strip("<>")
    parts = urlsplit(target)
    if not target or target.startswith("#"):
        return None
    if parts.scheme or parts.netloc:
        return None if parts.scheme.lower() in {"http", "https", "mailto"} else "unsafe link scheme: " + target
    decoded = unquote(parts.path)
    if not decoded:
        return None
    path = ((root / source).parent / decoded).resolve()
    try:
        relative = path.relative_to(root.resolve()).as_posix()
    except ValueError:
        return "link escapes repository: " + target
    if relative not in allowed:
        return "link targets non-public file: " + target
    if not path.is_file():
        return "missing public link target: " + target
    return None


def run_checks(root: Path = ROOT, staged: bool = False, check_portal: bool = True) -> dict:
    paths = load_public_paths(root)
    allowed = set(paths)
    errors, notes = [], []
    actual, selection = publication_files(root)
    for relative in sorted(set(actual) - allowed):
        errors.append("Not in public allowlist: " + relative)
    total, links = 0, 0
    for relative in paths:
        try:
            text = public_text(root, relative, paths)
        except (OSError, ValueError) as exc:
            errors.append(str(exc))
            continue
        total += len(text.encode("utf-8"))
        for issue in content_problems(text):
            errors.append(relative + ": " + issue)
        targets = markdown_links(text) if relative.endswith(".md") else []
        if relative.endswith(".html") and relative not in {"tools/portal_template.html", "tools/demo_template.html"}:
            parser = HTMLLinks()
            parser.feed(text)
            targets.extend(parser.links)
            match = re.search(r'<script id="portal-data" type="application/json">(.*?)</script>', text, re.DOTALL)
            if match:
                payload = json.loads(match.group(1))
                for document in payload.get("documents", {}).values():
                    parser = HTMLLinks()
                    parser.feed(document["html"])
                    targets.extend(parser.links)
        for target in targets:
            links += 1
            issue = link_problem(root, relative, target, allowed)
            if issue:
                errors.append(relative + ": " + issue)
    if check_portal:
        from build_portal import generated_pages
        for page, expected in generated_pages(root).items():
            if public_text(root, page, paths) != expected:
                errors.append("Stale public page: " + page + "; run python tools/build_portal.py")
    history = git_bytes(root, "rev-list", "--objects", "--all")
    history_paths = set()
    if history is not None:
        for line in history.decode("utf-8", errors="replace").splitlines():
            if " " not in line:
                continue
            relative = line.split(" ", 1)[1]
            # Directories appear as tree objects. File-path policy applies to all paths with a suffix.
            if Path(relative).suffix or any(p.lower() in PRIVATE_DIRECTORIES for p in Path(relative).parts):
                history_paths.add(relative)
                issue = policy_problem(relative)
                if issue:
                    errors.append("History requires private review (not auto-removed): " + relative)
    if staged:
        index = git_bytes(root, "ls-files", "--cached", "-z")
        if index is None or not index:
            errors.append("No Git index files; stage reviewed public files before --staged")
        else:
            for relative in sorted({p for p in index.decode("utf-8").split("\0") if p}):
                if relative not in allowed:
                    errors.append("Non-public file in Git index: " + relative)
                    continue
                raw = git_bytes(root, "show", ":" + relative)
                if raw is None:
                    errors.append("Cannot read Git index file: " + relative)
                    continue
                try:
                    text = raw.decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")
                    if text != public_text(root, relative, paths):
                        errors.append("Index differs from checked working file; review/restage: " + relative)
                    for issue in content_problems(text):
                        errors.append("Git index " + relative + ": " + issue)
                except (UnicodeError, ValueError, OSError) as exc:
                    errors.append("Invalid Git index content: " + relative + ": " + str(exc))
    notes.append("Allowlist and heuristic checks are not a complete copyright, confidentiality or Git object audit.")
    notes.append("No private material was opened; no charging firmware, equipment operation or certification was tested.")
    return {"status": "FAIL" if errors else "PASS", "visibility": "software-only", "public_files": len(paths),
            "public_utf8_bytes": total, "links_checked": links, "selection": selection,
            "historical_paths_checked": len(history_paths), "errors": errors, "notes": notes}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--staged", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        report = run_checks(staged=args.staged)
    except (OSError, UnicodeError, ValueError) as exc:
        print("FAIL: " + str(exc), file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"{report['status']}: software-only; {report['public_files']} public files; {report['links_checked']} links; {report['public_utf8_bytes']/1024:.1f} KiB")
        for issue in report["errors"]:
            print("ERROR: " + issue)
        for note in report["notes"]:
            print("NOTE: " + note)
    return 1 if report["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
