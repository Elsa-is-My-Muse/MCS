# MCS SECC / EVCC manufacturer survey

[中文](MCS_CONTROLLERS.md)

Reviewed on **2026-12-04**. This is a source-linked market index, not a ranking or purchasing recommendation. None of the products has been independently tested by this project. A manufacturer-confirmed entry means a public manufacturer claim was found; order codes and delivery status must be confirmed for the version being quoted.

The [structured records](data/mcs_controllers.json) contain roles, evidence levels, availability, review dates and source IDs. See the [MCS introduction](MCS_OVERVIEW.en.md) for terminology and the [source registry](MCS_SOURCES.en.md) for original pages and maintenance rules. Chinese and English notes share the same IDs and evidence; translation does not change product verification status.

## Charger-side SECC

| Manufacturer / supplier | Model / product | Confirmed public statement | Delivery evidence | Sources |
| --- | --- | --- | --- | --- |
| Vector | vSECC.MCS | The manufacturer identifies this as an MCS charger-side controller and specifies 10BASE-T1S communication. | Series production announced; confirm actual lead time. | [Vector](https://www.vector.com/en/product/vsecc-mcs/) · [Vector](https://www.vector.com/en/company/press/press-releases/vector-launches-communication-controller-for-megawatt-charging-into-series-production/) |
| ADVANTICS | ADM-CS-SPCC | Official technical documentation specifies MCS and 10BASE-T1S; the store describes the product as pre-production. | The store lists pre-production. | [ADVANTICS](https://documentation.advantics.fr/adm-cs-spcc/introduction.html) · [ADVANTICS](https://store.advantics.fr/charge-controllers/50-21-charge-station-controller.html) |
| Schargenet (Nanjing Jichong) | mSECC | The official article explicitly lists ISO 15118-20 MCS and 10BASE-T1S support. | Listed; contact the supplier for delivery. | [Schargenet](https://www.schargenet.com/article/msecc-an-intelligent-communication-platform-designed-for-the-second-generation-secc-systems-in-the-industry.html) |
| Shenzhen Yineng Technology | MCS System SECC/EVCC | The MCS product family on the official site includes both vehicle-side and charger-side products, 10BASE-T1S and ISO 15118-20. | Family listed; confirm a separate order code. | [Shenzhen Yineng Technology](https://www.yineng9.com/en/product/29) |
| Hangzhou E-Mobility Technology | EM-SECC-MCS | The official product catalogue lists this MCS charger-side controller. | Listed; contact the supplier for delivery. | [Hangzhou E-Mobility Technology](https://www.emobilitytech.cn/products.html) |
| Shenzhen Gigawatt | TransX-SE-MCS | The dedicated official model page specifies charger-side MCS, 10BASE-T1S and ISO 15118-20. | Listed; contact the supplier for delivery. | [Shenzhen Gigawatt](https://www.szgigawatt.com/ProDetail.aspx?ProId=40) |

## Vehicle-side EVCC

| Manufacturer / supplier | Model / product | Confirmed public statement | Delivery evidence | Sources |
| --- | --- | --- | --- | --- |
| ADVANTICS | ADM-CS-MEVC | Official vehicle controller documentation and the store explicitly identify MCS charging support. | Listed; contact the supplier for delivery. | [ADVANTICS](https://documentation.advantics.fr/adm-cs-mevc/introduction.html) · [ADVANTICS](https://store.advantics.fr/charge-controllers/51-20-ev-charge-controller-ccs.html) |
| Dropbeats | DB-EVCC-560 | The manufacturer explicitly lists vehicle-side MCS, 10BASE-T1S, ID and CE communication. | Listed; contact the supplier for delivery. | [Dropbeats](https://www.drop-beats.com/products_detail/26.html) |
| chargebyte | Charge Control L MCS | The official announcement dated 2026-04-29 describes an MCS communication controller for heavy-duty vehicles. | Pre-orders in the 2026-04-29 announcement; later delivery unconfirmed. | [chargebyte](https://chargebyte.com/artikel/chargebyte-at-act-expo-stand-alone-charge-controller-for-megawatt-charging-in-heavy-duty-vehicles) |
| Shenzhen Yineng Technology | MCS System SECC/EVCC | The MCS product family on the official site includes both vehicle-side and charger-side products, 10BASE-T1S and ISO 15118-20. | Family listed; confirm a separate order code. | [Shenzhen Yineng Technology](https://www.yineng9.com/en/product/29) |
| Hangzhou E-Mobility Technology | EM-EVCC-MCS | The official product catalogue lists this MCS vehicle-side controller, ISO 15118-20 and 10BASE-T1S. | Listed; contact the supplier for delivery. | [Hangzhou E-Mobility Technology](https://www.emobilitytech.cn/products.html) |
| Maiyuxin | EVCC charging control module (MCS) | The supplier product page explicitly describes a vehicle-side MCS controller and 10BASE-T1S. | Supplier listing; order code and original manufacturer unconfirmed. | [Maiyuxin](https://www.maiyuxin.com/products-detail_mcs-evcc-charging-communication-controller.html) |

## Leads needing more evidence

| Lead | Evidence available | Current conclusion | What is missing |
| --- | --- | --- | --- |
| Dropbeats DB-SECC-602 | A [CODICO public distributor listing](https://www.codico.com/de/db-secc-602-dc-evse-charging-controller-for-mcs) names an MCS charger-side product | Distributor lead, pending manufacturer confirmation | Manufacturer model page, firmware and delivery statement |
| Watt & Well EVI + EVIX-MCS | The [public revAK datasheet](https://wattandwell.com/app/uploads/EVI-Cx-Ax-datasheet.pdf) includes an extension but labels the MCS charging point as under development | Historical development evidence; current delivery unconfirmed | Product status newer than the 2024-11 revision or a delivery announcement |
| Kaimai | A maintainer-provided lead; no article establishing the company identity and model was obtained | **Unverified**; this does not establish absence of an MCS product | Exact company / WeChat account, article title, date, original link and model |
| Gigawatt MCS EVCC | TransX-SE-MCS is confirmed as charger-side; ordinary TransX-EV / EV-Pro products do not establish MCS EVCC support | No dedicated MCS EVCC confirmed in this survey | A product source explicitly identifying MCS, vehicle-side use and the communication link |

## Details that need careful classification

- Charge Control L MCS is a vehicle-side controller and is classified as EVCC.
- ISO 15118-20 support or an ordinary RJ45 port alone does not establish an MCS vehicle-to-charger link.
- Selling an MCS cable, connector or complete charger does not establish that a manufacturer sells a separate SECC / EVCC.
- A product page, pre-orders, pre-production and a series-production announcement are recorded separately.
- The evidence for Gigawatt is its dedicated website model page; its MCS WeChat launch article remains unverified. Kaimai remains a lead without an invented model number.
- For Schargenet, confirm the selected physical communication module and software baseline. For Yineng, confirm separate vehicle-side and charger-side order codes. For Maiyuxin, the original manufacturer and distinct order code remain unconfirmed.

Only original short summaries and external links are distributed. There are no copied datasheets, complete WeChat articles, standards or hardware designs. Corrections with exact models and primary sources are welcome through Issues or pull requests.
