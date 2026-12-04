# Software development guide

[中文](DEVELOPMENT.md)

## Environment

Python **3.10+**. Default tools use only the standard library. They need no CAD software, PDF libraries, compiler, device, complete standard or private hardware data. Git is used for index / history checks; an extracted ZIP also supports software checks and tests.

## Run an example

Open the [lab](../software/demo.en.html), or run:

```sh
python -m software.mcs_demo software/examples/normal_session.json
```

See the [architecture](../software/ARCHITECTURE.en.md) and [scenario format](../software/SCENARIO_FORMAT.en.md). The original teaching model has no equipment connection capability.

## Checks and tests

```sh
python tools/check_repository.py
python -m unittest discover -s tests -v
python tools/build_portal.py --check
```

Checks cover the public allowlist, file types, private-material signatures, link targets, generated page synchronization and Git tracking scope. They do not operate equipment, execute hardware generators or validate charging capability.

## Maintain both languages

Chinese documents keep their original `.md` paths. English counterparts use `.en.md` and link back to Chinese. Keep claims, limitations, source URLs and technical identifiers aligned; translate explanations, not model JSON keys or event names.

The generator reads `tools/portal_template.html`, `tools/demo_template.html` and `tools/translations.json`. It builds `index.html`, `index.en.html`, `software/demo.html` and `software/demo.en.html`. Each page is standalone and can open directly. Resource cards, search, reader buttons, manual controls and status messages are translated. Both labs share the same model code and embed the same JSON scenarios.

After editing a public document, translation catalogue or template, run:

```sh
python tools/build_portal.py
```

The portals read only allowlisted documents, never private directories. Language switching in the reader opens the corresponding document; switching lab languages starts a new run. Pages copy commands but do not execute them. Keep translated documents and the shared catalogue in the same PR.

## Export an independent public copy

```sh
python tools/export_public.py
```

Outputs are `dist/mcs-software-public/` and `dist/mcs-software-public.zip`. If the output directory contains unlisted files, export stops instead of recursively deleting data. Review and back up extra files yourself.

Open either portal directly. If HTTP is needed, serve only the export:

```sh
python -m http.server 8000 --bind 127.0.0.1 --directory dist/mcs-software-public
```

Visit local `http://127.0.0.1:8000/`. Never start a default file server at the mixed workspace root: ignored files can still be served over HTTP.

## New public files

Confirm that material is publishable software or original documentation before adding it to `PUBLIC_FILES.json`. Do not add designs, standards, old archives or secrets merely to satisfy a check. Rebuild pages, run tests and verify that the clean export works without private data. See the [source rules](MCS_SOURCES.en.md) when changing market records.
