# Software-only publication scope

[中文](PUBLIC_SCOPE.md)

The public release contains **original offline teaching software, maintenance tools, synthetic examples, usage documents, MCS learning notes and source-linked market summaries**. Manufacturer material is represented by original short summaries and links, not bundled attachments or complete articles. A file being present on a user's disk does not authorize publication. The sole public list is [PUBLIC_FILES.json](../PUBLIC_FILES.json).

## Excluded material

- Schematics, PCBs, component / footprint libraries, BOMs, netlists, drawing exports, review pictures and design calculations.
- MCU / connector pins, hardware interface JSON, supply / circuit parameters and scripts that can reconstruct hardware.
- Hardware design notes, previous bilingual communication material and the old mixed portal, all retained locally.
- Complete standards, scans, screenshots, standards inside archives and unauthorized long excerpts.
- Private keys, customer material, internal documents and other unauthorized material.

Private source material stays in `local-only/`, excluded by `.gitignore`. The public LICENSE grants no rights to private files. Previous hardware licensing and delivery explanations are historical backups, not public grants.

## Preventing indirect disclosure

1. Exclude reconstructive software, derived interfaces, schematic PDFs, BOMs and private design data in test firmware, as well as drawings themselves.
2. Build portals strictly from the allowlist; do not traverse every Markdown file. Do not publish old portals or local screenshots.
3. Copy allowlisted files individually; do not recursively archive the workspace, `.git`, private directories, caches or previous archives.
4. Reject unlisted publication candidates and links to private files; already tracked private content must also be detected.
5. Compare real Git index contents against reviewed files, not only filenames on disk.
6. Prefer direct offline page opening. Serve only the clean export over HTTP, not the mixed workspace.

## Review remains necessary

Allowlisting and automatic scans reduce accidental disclosure but are not confidentiality, copyright or licensing audits. Maintainers must read public code, comments, examples, documents and generated HTML. Renaming a prohibited file does not make it public. Ignore rules cannot recall already published copies or revoke credentials. These tools do not rewrite history or force-push.

English documents and translated pages use the same allowlist. Translation does not expand the public scope or authorize private or external material.
