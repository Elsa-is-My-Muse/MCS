# MCS introduction and software learning path

[中文](MCS_OVERVIEW.md)

Reference review date: 2026-12-04. This is original reading guidance based on the organization and manufacturer sources linked below. It does not reproduce standard clauses, message definitions, drawings or manufacturer articles.

## Names and responsibilities

| Term | Meaning in this repository | What to verify in product material |
| --- | --- | --- |
| MCS | Megawatt Charging System, for high-power DC charging of heavy-duty vehicles and related applications | Whether the material describes a connector, complete charger, communication controller or software |
| EVCC | Electric Vehicle Communication Controller, on the vehicle side | Explicit MCS support, actual software version and vehicle integration interfaces |
| SECC | Supply Equipment Communication Controller, on the charger side | Explicit MCS support and boundaries with power control and backend systems |
| 10BASE-T1S | Single-pair Ethernet technology explicitly listed in MCS controller offerings | Evidence for the vehicle-to-charger link; an ordinary management Ethernet port does not establish this |
| ISO 15118-20 | A protocol basis cited by manufacturers for MCS high-level communication | A statement of support for this standard alone does not establish a complete MCS implementation |
| OCPP | A protocol between charging equipment and a management backend | Backend support and vehicle-to-charger MCS support must be checked separately |

See [CharIN Truck & Bus](https://www.charin.global/industries/truck-bus/) for industry background. [Vector vSECC.MCS](https://www.vector.com/en/product/vsecc-mcs/) provides an example of vehicle-to-charger communication, 10BASE-T1S and backend interfaces. [ADVANTICS ADM-CS-MEVC](https://documentation.advantics.fr/adm-cs-mevc/introduction.html) is a vehicle-side example. This page makes no inference about the current publication status of standards or certification requirements.

## Reading from a software perspective

Start with roles and responsibilities. Vehicle data inputs, vehicle-to-charger communication, internal charger power control and the operator backend are separate interfaces. An EVCC or SECC name does not establish every function a project needs. Ask the supplier for the MCS feature set of the same hardware revision and software baseline you intend to use.

Then examine the evidence. A dedicated manufacturer model page establishes a public product claim. A store notice about pre-production or pre-orders concerns delivery. Public demonstrations and independent tests are different evidence again. This repository has not independently tested the commercial controllers and does not describe manufacturer claims as certified interoperability.

Finally, plan learning tasks. The code here is an independent offline teaching model for input validation, state transitions, power limiting, accumulated energy, logs and regression tests. It does not implement MCS messages, EXI encoding, TLS sessions, discovery, vehicle-to-charger handshakes or physical control.

## Suggested reading order

1. Open the [offline lab](../software/demo.en.html) and replay the normal, power-limited and fault-recovery scenarios.
2. Use the [quick start](../software/QUICKSTART.en.md) to run the same synthetic input in Python.
3. Read the [architecture](../software/ARCHITECTURE.en.md) and [scenario format](../software/SCENARIO_FORMAT.en.md), keeping teaching events separate from real protocols.
4. Check the [SECC / EVCC survey](MCS_CONTROLLERS.en.md), starting with the required vehicle-side or charger-side role.
5. Follow the [source registry](MCS_SOURCES.en.md) to confirm versions, samples, licensing and lead times on the original sites.
6. If implementing a real protocol later, keep separate, legitimately sourced requirements, version records and interoperability tests. Offline model results are not equipment validation.

## Facts to request from suppliers

- Exact order code, hardware revision, firmware version and SECC / EVCC role.
- MCS protocol baseline and vehicle-to-charger link, including extra modules or paid software options.
- Sample, pre-production or production status, lead time and maintenance lifecycle.
- Licensing and redistribution rights for SDKs, API documents, examples and logging tools.
- Tested vehicle / charger partners, software combinations and publishable test records.
- Delivered scope for diagnostics, updates, certificate management and related functions.

These are research questions, not wiring instructions, power-system design or standard clauses. Hardware drawings, derived interface data, standards and unauthorized vendor packages are not distributed with this repository.
