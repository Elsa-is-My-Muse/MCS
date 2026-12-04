# MCS Software & Reference Library

**Software only. No private hardware, design-derived interfaces, or copyrighted standards are distributed.**

[中文](README.md) · [Online portal](https://elsa-is-my-muse.github.io/MCS/) · [GitHub](https://github.com/Elsa-is-My-Muse/MCS) · [Offline portal](index.html) · [Interactive lab](software/demo.html)

## MCS reference notes

Original Chinese notes provide an [MCS introduction](docs/MCS_OVERVIEW.md), a [SECC / EVCC market survey](docs/MCS_CONTROLLERS.md), a [source registry](docs/MCS_SOURCES.md), and [structured JSON](docs/data/mcs_controllers.json). Reviewed on 2026-12-04. Manufacturer claims, supplier listings, pre-orders, pre-production and pending leads are recorded separately. No third-party documents or private hardware are bundled; commercial controllers have not been independently tested by this project.

## What is implemented

- An original, hardware-free teaching model: fictional session events, state transitions, minimum-of-three power limiting, and energy accumulation.
- A standalone offline HTML lab with step-by-step replay, three presets, manual controls, a plot, and event logs.
- A standard-library Python CLI, synthetic JSON scenarios, expected results, and regression tests.
- An allowlisted documentation portal, publication checker, and clean software export utility.

This teaching model was newly written for this repository. It is **not** recovered firmware, an EVCC/SECC implementation, a charging protocol stack, a driver, or a physical safety system. Events and numeric limits are invented teaching conventions, not standard requirements or device ratings. It never connects to equipment.

## Run

Open `software/demo.html` directly in a browser. No server, CDN, external packages, or network connection is required.

With Python 3.10+ from the repository root:

```sh
python -m software.mcs_demo
python -m software.mcs_demo software/examples/power_limited.json
python -m unittest discover -s tests -v
python tools/check_repository.py
python tools/export_public.py
```

The normal synthetic scenario ends at `stopped`, 120 simulated seconds, and approximately 0.2666666667 kWh. The power-limited case ends at 300 seconds and 0.5 kWh. These are model results only, not measurement or billing evidence.

See the Chinese [quick start](software/QUICKSTART.md), [architecture](software/ARCHITECTURE.md), [scenario contract](software/SCENARIO_FORMAT.md), [tests and limitations](software/TESTING.md), and [inventory](docs/SOFTWARE_INVENTORY.md).

## Publication boundary

Upload only the clean `dist/mcs-software-public/` directory. Never upload the mixed local workspace or serve its root over HTTP. The explicit public list is [PUBLIC_FILES.json](PUBLIC_FILES.json); private originals stay local and receive no public license grant.

Original public software/configuration: [MIT](LICENSE). Original public explanatory documentation: [CC-BY-4.0](LICENSES/CC-BY-4.0.txt). Review [scope](docs/PUBLIC_SCOPE.md), [safety](SAFETY.md), and [contribution rules](CONTRIBUTING.md) before publication. Automated checks are not a rights or confidentiality audit.
