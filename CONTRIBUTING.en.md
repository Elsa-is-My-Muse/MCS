# Contributing software and original reference notes

[中文](CONTRIBUTING.md)

This repository accepts original public offline software, maintenance tools, synthetic scenarios, tests, documentation and source-linked market notes. Read the [scope](docs/PUBLIC_SCOPE.en.md), [software boundaries](software/README.en.md) and [licenses](LICENSES/README.en.md).

1. Describe the issue, impact, reproduction and expected result. Do not attach hardware designs, standards, customer material or secrets.
2. Keep each PR focused and state which tests actually ran and what remains untested.
3. Maintain Chinese and English documents together. Update the shared translation catalogue for interface changes, then regenerate both portals and labs using `python tools/build_portal.py`.
4. Add files to `PUBLIC_FILES.json` only after confirming rights and confidentiality; an allowlist is not a substitute for review.
5. Do not submit drawings, BOMs, pin mappings, circuit / supply parameters, schematic generators, complete standards or screenshots of standards.
6. Software tool tests are not evidence of firmware, charging capability or hardware compliance.
7. For market notes, supply original URLs, exact dates and models. Preserve the distinction between claims, delivery status and independent tests in both languages.

```sh
python tools/build_portal.py --check
python tools/check_repository.py
python -m unittest discover -s tests -v
```

Contribute original software / configuration under MIT and original public documentation under CC-BY-4.0. Review third-party licenses before adding material. Contributors retain copyright and confirm that they can publish their work. Respect participant privacy.
