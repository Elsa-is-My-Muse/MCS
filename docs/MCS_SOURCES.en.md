# MCS sources and update rules

[中文](MCS_SOURCES.md)

Reviewed on 2026-12-04. This repository publishes original reading notes, short factual summaries and a source index. External articles, datasheets, trademarks, pictures and standards remain the property of their rights holders; this project's licenses do not grant redistribution rights to those materials. Detailed source records are in the `sources` array of the [JSON registry](data/mcs_controllers.json).

## Evidence levels

| JSON value | Meaning | Supported conclusion |
| --- | --- | --- |
| `manufacturer_confirmed` | A manufacturer model page, catalogue or official document was reviewed | The manufacturer publicly claims the product role and features |
| `supplier_confirmed` | A supplier's own product page was reviewed | The supplier lists the product; the original manufacturer and order code may still need confirmation |
| `distributor_listing` | A public distributor listing exists | A lead requiring manufacturer evidence |
| `historical_development_document` | A historical development document exists | The development status of that revision, not current production |
| `unverified_lead` | A verifiable original page is missing | A lead only; no conclusion about product existence |

Every `independently_tested` field is `false`. This project has not purchased, operated or validated these commercial devices and does not describe manufacturer claims as successful independent tests.

## Public sources used

These are titles and source links, not bundled downloads. Only this project's original summaries and links are published.

- **charin** — CharIN: [Truck & Bus / MCS background](https://www.charin.global/industries/truck-bus/).
- **vector** — Vector: [vSECC.MCS](https://www.vector.com/en/product/vsecc-mcs/).
- **vector-series** — Vector: [Vector Launches Communication Controller for Megawatt Charging into Series Production](https://www.vector.com/en/company/press/press-releases/vector-launches-communication-controller-for-megawatt-charging-into-series-production/).
- **adv-spcc** — ADVANTICS: [ADM-CS-SPCC technical data](https://documentation.advantics.fr/adm-cs-spcc/introduction.html).
- **adv-spcc-store** — ADVANTICS: [Single Pistol Charge Controller](https://store.advantics.fr/charge-controllers/50-21-charge-station-controller.html).
- **adv-mevc** — ADVANTICS: [ADM-CS-MEVC technical data](https://documentation.advantics.fr/adm-cs-mevc/introduction.html).
- **adv-mevc-store** — ADVANTICS: [MCS Electric Vehicle Charge Controller](https://store.advantics.fr/charge-controllers/51-20-ev-charge-controller-ccs.html).
- **drop-secc** — CODICO: [DB-SECC-602 DC EVSE Charging Controller for MCS](https://www.codico.com/de/db-secc-602-dc-evse-charging-controller-for-mcs).
- **drop-evcc** — Dropbeats: [DB EVCC 560](https://www.drop-beats.com/products_detail/26.html).
- **chargebyte** — chargebyte: [Stand-alone Charge Controller for Megawatt Charging in Heavy-duty Vehicles](https://chargebyte.com/artikel/chargebyte-at-act-expo-stand-alone-charge-controller-for-megawatt-charging-in-heavy-duty-vehicles); page date 2026-04-29.
- **schargenet** — Schargenet: [mSECC: An intelligent communication platform designed for the second-generation SECC systems in the industry.](https://www.schargenet.com/article/msecc-an-intelligent-communication-platform-designed-for-the-second-generation-secc-systems-in-the-industry.html); page date 2026-07-28.
- **wattwell** — Watt & Well: [EVI-Cx-Ax datasheet revAK, revision 2024-11](https://wattandwell.com/app/uploads/EVI-Cx-Ax-datasheet.pdf); cited revision 2024-11.
- **yineng** — Shenzhen Yineng Technology: [MCS System SECC/EVCC](https://www.yineng9.com/en/product/29).
- **emobility** — Hangzhou E-Mobility Technology: [Product catalogue / MCS megawatt charging](https://www.emobilitytech.cn/products.html).
- **maiyuxin** — Maiyuxin: [Vehicle-side EVCC module for MCS megawatt charging](https://www.maiyuxin.com/products-detail_mcs-evcc-charging-communication-controller.html).
- **gigawatt** — Shenzhen Gigawatt: [TransX-SE-MCS](https://www.szgigawatt.com/ProDetail.aspx?ProId=40).
- **gigawatt-contact** — Shenzhen Gigawatt: [Contact / official WeChat account](https://www.szgigawatt.com/Contact.aspx?ClassID=23).


The Watt & Well entry retains only an external link and the development status of the cited revision; the PDF, wiring diagrams and parameter tables are not copied. The Dropbeats SECC lead uses a distributor's public product name; material marked confidential is not mirrored.

## WeChat verification

Gigawatt's website links its official account, named “吉瓦特充换电解决方案” (Gigawatt charging and battery swapping solutions). The MCS model evidence in this survey comes from its website, not a verified MCS WeChat launch article. Kaimai remains unverified because the exact company identity and article body have not been established.

For a new WeChat source, record the account, complete article title, absolute publication date, original link, company identity, exact model and the delivery stage stated in the article. Identify reposts as reposts. If the body cannot be opened, keep the source unverified; do not infer SECC / EVCC roles or production from the title alone.

## Maintaining both languages

1. Update `docs/data/mcs_controllers.json`. Keep stable product IDs, use `sides` only when supported by evidence and use `null` for an unknown model.
2. Add sources to `sources` and reference them through `source_ids`. Keep shared roles, dates, availability and URLs unchanged by translation.
3. Maintain Chinese `summary` / `notes` and English `summary_en` / `notes_en`, plus translated publisher and title fields. Preserve the original source titles.
4. Update both versions of the [survey](MCS_CONTROLLERS.en.md). Separate delivery stage from technical capability, and access date from article date.
5. Run `python tools/build_portal.py`, `python tools/check_repository.py` and the tests, then regenerate the allowlisted export.
6. Explain changed products, previous conclusions, new evidence and dates in the PR. Retain necessary correction records.

External links are not guaranteed to remain available. Public access is not redistribution permission. New material must follow the [publication scope](PUBLIC_SCOPE.en.md) and [third-party notices](../THIRD_PARTY_NOTICES.en.md).
