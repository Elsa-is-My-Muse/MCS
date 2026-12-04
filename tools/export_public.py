#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Export only approved public software into a clean directory and deterministic ZIP."""
from __future__ import annotations

import argparse
import zipfile
from pathlib import Path

from public_scope import ROOT, ScopeError, load_public_paths, public_text

NAME = 'mcs-software-public'


def checked_output(root: Path, paths: list[str]) -> tuple[Path, Path]:
    output = root / 'dist' / NAME
    archive = root / 'dist' / (NAME + '.zip')
    for path in (root / 'dist', output, archive):
        if path.is_symlink() or (hasattr(path,'is_junction') and path.is_junction()):
            raise ScopeError('Refusing linked output: ' + str(path))
        try:
            path.resolve().relative_to(root.resolve())
        except ValueError as exc:
            raise ScopeError('Output escapes project') from exc
    if output.exists():
        if not output.is_dir():
            raise ScopeError('Export destination is not a directory')
        extras = []
        for path in output.rglob('*'):
            relative = path.relative_to(output).as_posix()
            if path.is_symlink() or (hasattr(path,'is_junction') and path.is_junction()):
                raise ScopeError('Refusing linked object in export: ' + relative)
            if path.is_file() and relative not in paths:
                extras.append(relative)
        if extras:
            raise ScopeError('Export contains extra files; review/move them manually: ' + ', '.join(sorted(extras)))
    return output, archive


def export_public(root: Path = ROOT, verify: bool = True) -> dict:
    paths = load_public_paths(root)
    if verify:
        from check_repository import run_checks
        report = run_checks(root)
        if report['errors']:
            raise ScopeError('Public checks failed: ' + '; '.join(report['errors']))
    # Preflight all reads before writing. Only allowlist files are ever read/copied.
    contents = {relative: public_text(root,relative,paths).encode('utf-8') for relative in paths}
    output, archive = checked_output(root,paths)
    output.mkdir(parents=True,exist_ok=True)
    for relative, data in contents.items():
        target = output / relative
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_bytes(data)
    with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as bundle:
        for relative in paths:
            info=zipfile.ZipInfo(NAME+'/'+relative,date_time=(2026,1,1,0,0,0))
            info.compress_type=zipfile.ZIP_DEFLATED
            info.external_attr=0o100644 << 16
            bundle.writestr(info,contents[relative])
    return {'visibility':'software-only','files':len(paths),'bytes':sum(map(len,contents.values())),
            'directory':str(output),'archive':str(archive)}


def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    try:
        result=export_public()
    except (OSError,ValueError) as exc:
        print('FAIL: '+str(exc))
        return 1
    print(f"EXPORTED {result['files']} public software files, {result['bytes']/1024:.1f} KiB")
    print(result['directory'])
    print(result['archive'])
    print('Use ONLY this clean directory for publication. No Git commit or upload was performed.')
    return 0


if __name__=='__main__':
    raise SystemExit(main())
