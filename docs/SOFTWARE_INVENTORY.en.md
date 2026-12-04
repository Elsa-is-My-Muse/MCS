# Software inventory and actual boundaries

[中文](SOFTWARE_INVENTORY.md)

Initial software inventory: 2026-11-20. Reference update: 2026-12-04.

## Why the earlier release appeared sparse

The earlier public directory mainly contained maintenance tools, licensing and publishing instructions rather than charging software. Its software directory had no EVCC / SECC firmware, protocol stack, board drivers or equipment control. Document count does not establish application completeness.

Other local scripts primarily generate hardware designs, check designs or export interfaces. They could disclose private design data and were not moved into the release to increase its size. Private files remain local and outside public licensing.

## Actual software additions

| Deliverable | Purpose | What it does not establish |
| --- | --- | --- |
| `software/mcs_demo.py` | Offline event model, minimum-of-three power limiting and energy integration | No charging protocol or firmware |
| Browser lab | Step replay, presets, manual actions, logs and plots | No equipment connection or network communication |
| `software/examples/` | Normal, power-limited and fault-recovery synthetic scenarios | No standard messages or device parameters |
| Architecture, format and testing guides | Run, understand and modify the example | No standard interpretation or compliance evidence |

States, events and parameters are original teaching conventions, not extracted from private designs or copyrighted standards. Restricted material has not been renamed and redistributed, and hardware generators are not bundled.

## Reference additions on 2026-12-04

The release adds an MCS introduction, SECC / EVCC survey, source registry and JSON containing 14 product / manufacturer leads. Original summaries link to sources. Gigawatt's dedicated SECC model is verified at the website-claim level; Kaimai remains unverified. These notes add no protocol implementation or commercial equipment test results.

## Bilingual edition

Chinese and English documentation, portals and labs are provided. Shared templates and scenario data keep the browser model identical across languages. Translation adds accessibility, not new equipment or protocol capability. Market notes preserve the same evidence and verification state.

## Still missing

Real EVCC / SECC firmware, equipment drivers, message codecs, network handshakes, certificate chains, vehicle interoperability and power-stage control are not implemented. There is no real-time scheduling, concurrency, safety interlock or physical fault diagnosis. A fault event is a supplied teaching label.

Stop and fault only set simulated power to zero in memory. They cannot interrupt physical power or act as protection. Do not use the examples for equipment control. See the [software overview](../software/README.en.md); capabilities are defined by runnable source, tests and reproduction commands. Hardware and standard originals remain local and outside the public license.
