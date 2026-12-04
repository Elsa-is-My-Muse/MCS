# MCS Software & Reference Library

[中文](README.md)

**MCS learning notes, an offline software lab and a source-linked SECC / EVCC market survey.** Public content consists of software, synthetic examples, original summaries and source links. Hardware designs, complete standards and unauthorized vendor attachments stay private.

[Online English portal](https://elsa-is-my-muse.github.io/MCS/index.en.html) · [GitHub repository](https://github.com/Elsa-is-My-Muse/MCS) · [Offline portal](index.en.html) · [Quick start](software/QUICKSTART.en.md)

## Chinese and English editions

[English portal](index.en.html) / [中文门户](index.html) · [English lab](software/demo.en.html) / [中文实验台](software/demo.html). All 22 main document pairs have matching language navigation. The portals retain the selected document when switching language. Both labs share the model and synthetic scenarios, with stable report JSON keys.

## What you can do

Use an original offline event model in your browser to inspect states, simulated power, accumulated energy and logs. Run the same three scenarios in Python, read the code, modify synthetic inputs and run the tests. It provides a runnable, reproducible starting point with explicit boundaries.

The model is independent teaching code, not recovered private firmware. It does not implement MCS protocols, real EVCC / SECC firmware, drivers, message encoding, equipment communication or physical charging control. See the [inventory](docs/SOFTWARE_INVENTORY.en.md).

## MCS reference material

| Material | Entry point |
| --- | --- |
| MCS, SECC / EVCC and a software learning path | [MCS introduction](docs/MCS_OVERVIEW.en.md) |
| Charger-side / vehicle-side products, delivery stages and pending leads | [Manufacturer survey](docs/MCS_CONTROLLERS.en.md) |
| Original sources, WeChat verification and update rules | [Source registry](docs/MCS_SOURCES.en.md) |
| 14 product / manufacturer leads and 17 sources | [Structured JSON](docs/data/mcs_controllers.json) |

The market survey was reviewed on **2026-12-04**. Gigawatt TransX-SE-MCS has a dedicated official model page; Kaimai remains unverified. Manufacturer claims, pre-orders, pre-production and production announcements are recorded separately. Commercial devices have not been independently tested by this project.

## Get a result in one minute

**No installation:** open [software/demo.html](software/demo.en.html) and click **Replay scenario**. The lab supports step replay, normal / power-limited / fault-recovery presets, manual events, plots, history and copyable JSON.

**Python 3.10+, no external packages:**

```sh
python -m software.mcs_demo
python -m software.mcs_demo software/examples/power_limited.json
python -m unittest discover -s tests -v
```

The normal example ends at `stopped`, 120 simulated seconds and 0.2666666667 kWh. The limited example ends at 300 seconds and 0.5 kWh. These are fictional model values, not equipment configuration, billing or safety evidence.

## Useful starting points

| Content | Entry points |
| --- | --- |
| Runnable code and API | [Python model](software/mcs_demo.py), [architecture](software/ARCHITECTURE.en.md) |
| Visual interaction | [Offline lab](software/demo.en.html), [quick start](software/QUICKSTART.en.md) |
| Inputs and outputs | [Scenario format](software/SCENARIO_FORMAT.en.md), [reference summaries](software/examples/expected_results.json) |
| Regression tests and limits | [Testing guide](software/TESTING.en.md), [test code](tests/test_mcs_demo.py) |
| Maintenance | [Development guide](docs/DEVELOPMENT.en.md), [public allowlist](PUBLIC_FILES.json) |
| All documents | [Documentation index](docs/README.en.md) |

The model's states and limits are custom conventions. It does not reproduce standard messages, timing or private hardware parameters. Stop and fault only change in-memory values and cannot interrupt physical power.

## Publish a clean copy

```sh
python tools/build_portal.py
python tools/check_repository.py
python tools/export_public.py
```

The generator builds both portal languages and both lab languages from shared templates and a translation catalogue. Each Markdown document links to its counterpart. JSON keys, scenario files and calculations are shared.

**Publish only the clean `dist/mcs-software-public/` directory; never upload the mixed local MCS folder.** See the [publishing guide](docs/GITHUB_PUBLISHING.en.md). Do not serve the mixed workspace root over HTTP.

## Public and private material

[PUBLIC_FILES.json](PUBLIC_FILES.json) explicitly lists public source, tests, synthetic data, pages and original documents. Schematics, PCB files, BOMs, derived pin / interface data, hardware generators, complete standards and the old mixed portal are excluded. Local private originals remain in `local-only/` and receive no public license grant.

Original public software and configuration use [MIT](LICENSE). Original explanatory documents use [CC-BY-4.0](LICENSES/CC-BY-4.0.txt). Read [contribution rules](CONTRIBUTING.en.md), [safety](SAFETY.en.md) and [scope](docs/PUBLIC_SCOPE.en.md). Automatic checks do not replace a rights, confidentiality or licensing review.
