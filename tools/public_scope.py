#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Explicit software-only publication boundary shared by all public tools."""
from __future__ import annotations

import json
import re
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "PUBLIC_FILES.json"
MAX_FILE_BYTES = 2 * 1024 * 1024
PRIVATE_DIRECTORIES = {"local-only", "hardware", "interfaces", ".git", ".venv", "venv", "__pycache__", "dist", "build", "node_modules"}
FORBIDDEN_SUFFIXES = {".pdf", ".doc", ".docx", ".zip", ".7z", ".rar", ".tar", ".gz", ".png", ".jpg", ".jpeg", ".svg", ".csv", ".xml", ".asc", ".gbr", ".gerber", ".step", ".stp", ".pem", ".key", ".p12", ".pfx"}


class ScopeError(ValueError):
    """An input violates the public software boundary."""


def policy_problem(relative: str, size: int = 0) -> str | None:
    if not isinstance(relative, str) or not relative or "\\" in relative:
        return "path must be a nonempty repository-relative POSIX path"
    path = PurePosixPath(relative)
    if path.is_absolute() or ".." in path.parts or ":" in relative or str(path) != relative:
        return "absolute, traversing or noncanonical path"
    if any(part.lower() in PRIVATE_DIRECTORIES for part in path.parts):
        return "private/design/generated directory is not public"
    suffix = path.suffix.lower()
    if suffix in FORBIDDEN_SUFFIXES or suffix.startswith(".kicad_"):
        return "binary/archive/design file is excluded from the software-only release"
    lower = path.name.lower()
    if lower.startswith(".env") and lower != ".env.example":
        return "environment file may contain secrets"
    if size > MAX_FILE_BYTES:
        return "file exceeds software-only 2 MiB review limit"
    allowed = {".py", ".md", ".html", ".json", ".txt", ".yml", ".yaml"}
    if suffix not in allowed and relative not in {"LICENSE", ".gitignore", ".gitattributes", ".nojekyll"}:
        return "file type has not been approved for public software"
    return None


def load_public_paths(root: Path = ROOT) -> list[str]:
    data = json.loads((root / MANIFEST).read_text(encoding="utf-8-sig"))
    if data.get("schema_version") != 1 or data.get("visibility") != "software-only":
        raise ScopeError("PUBLIC_FILES.json must declare schema_version 1 and software-only visibility")
    paths = data.get("files")
    if not isinstance(paths, list) or not paths or any(not isinstance(item, str) for item in paths):
        raise ScopeError("Public files must be an explicit nonempty list of paths")
    if len(paths) != len(set(paths)):
        raise ScopeError("Duplicate public path")
    if paths != sorted(paths):
        raise ScopeError("Public paths must be sorted deterministically")
    if MANIFEST not in paths:
        raise ScopeError("The allowlist must include itself")
    for relative in paths:
        issue = policy_problem(relative)
        if issue:
            raise ScopeError(f"{relative}: {issue}")
    return paths


def public_path(root: Path, relative: str, paths: list[str] | set[str] | None = None) -> Path:
    paths = load_public_paths(root) if paths is None else paths
    if relative not in paths:
        raise ScopeError("Not in public allowlist: " + relative)
    issue = policy_problem(relative)
    if issue:
        raise ScopeError(relative + ": " + issue)
    path = root / relative
    if not path.is_file():
        raise ScopeError("Missing public file: " + relative)
    cursor = path
    while cursor != root:
        if cursor.is_symlink() or (hasattr(cursor, "is_junction") and cursor.is_junction()):
            raise ScopeError("Symlink/junction cannot be published: " + relative)
        cursor = cursor.parent
    try:
        path.resolve().relative_to(root.resolve())
    except ValueError as exc:
        raise ScopeError("Public file resolves outside project: " + relative) from exc
    return path


def public_text(root: Path, relative: str, paths: list[str] | set[str] | None = None) -> str:
    path = public_path(root, relative, paths)
    issue = policy_problem(relative, path.stat().st_size)
    if issue:
        raise ScopeError(relative + ": " + issue)
    return path.read_text(encoding="utf-8-sig")


def content_problems(text: str) -> list[str]:
    """Small leak heuristics, not a copyright or confidentiality audit."""
    patterns = [
        (r"\(kicad_(?:sch|pcb|symbol_lib|wks)\b", "embedded CAD source"),
        (r'"(?:package_pin|mcu_pins|design_manifest|footprint_pad_report)"\s*:', "embedded design connectivity/manifest data"),
        (r"(?m)^\*PADS-PCB\*", "embedded board netlist"),
        (r"-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----", "private key material"),
        (r"(?:©|Copyright\s*(?:\(c\))?)\s*(?:ISO|IEC)\b", "publisher copyright marker requires private review"),
    ]
    return [message for pattern, message in patterns if re.search(pattern, text, re.IGNORECASE)]
