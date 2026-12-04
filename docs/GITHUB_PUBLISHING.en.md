# Publishing MCS software and references on GitHub

[中文](GITHUB_PUBLISHING.md)

Public repository: [Elsa-is-My-Muse/MCS](https://github.com/Elsa-is-My-Muse/MCS). [English portal](https://elsa-is-my-muse.github.io/MCS/index.en.html) and [Chinese portal](https://elsa-is-my-muse.github.io/MCS/) are deployed from the root of `main`.

Public content consists of software, original documentation, MCS notes and a source-linked market index. Manufacturer originals are links; standards and private hardware stay local. [PUBLIC_FILES.json](../PUBLIC_FILES.json) defines the release.

## Maintain an existing clean clone

```sh
python tools/build_portal.py
python tools/check_repository.py
python -m unittest discover -s tests -v
```

Add new reviewed files to the allowlist. Maintain both languages and commit all four generated pages. In a checked clean clone:

```sh
git add .
python tools/check_repository.py --staged
git diff --cached --stat
git diff --cached --name-only
git commit -m "docs: update MCS software and source-linked research"
git push
```

## Create a public copy from a mixed workspace

If local private material remains in `local-only/`, first run:

```sh
python tools/build_portal.py
python tools/check_repository.py
python -m unittest discover -s tests -v
python tools/export_public.py
```

Only `dist/mcs-software-public/` is the clean delivery directory. The exporter does not commit or upload and does not copy Git history from the mixed workspace. Keep the ZIP as a local deliverable rather than adding it to the source repository.

Initialize a new clean copy:

```sh
cd dist/mcs-software-public
git init -b main
python tools/check_repository.py
git add .
python tools/check_repository.py --staged
git commit -m "feat: publish MCS software lab and reference notes"
```

Set `origin` to the actual GitHub repository and push normally with `git push -u origin main`. Do not force-push or overwrite existing remote history. If the export directory has its own `.git`, the exporter refuses to overwrite it. Maintain the clone or use a new reviewed copy, preserving history.

## Visual browsing

Open `index.html` for Chinese or `index.en.html` for English. Both support offline search, categories and embedded reading. The corresponding labs are `software/demo.html` and `software/demo.en.html`. Publish only the clean public root through Pages or HTTP.

## Updating sources

Update the bilingual [structured registry](data/mcs_controllers.json), then both versions of the [survey](MCS_CONTROLLERS.en.md) and [source record](MCS_SOURCES.en.md). Do not download linked articles or PDFs into the repository. See [development](DEVELOPMENT.en.md), [third-party notices](../THIRD_PARTY_NOTICES.en.md) and [scope](PUBLIC_SCOPE.en.md).
