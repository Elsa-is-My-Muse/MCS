# 支持 MCS 的 SECC / EVCC 厂商资料

[English](MCS_CONTROLLERS.en.md)

核对日期：**2026-12-04**。这是带来源的市场资料索引，不是排名或采购推荐。所有条目均未由本项目独立实测；“厂商确认”只表示已找到厂商公开声明。型号和交付状态应以实际报价及对应版本为准。

[机器可读记录](data/mcs_controllers.json) 提供每个条目的角色、证据等级、供货状态、核对日期和来源 ID。相关名词见 [MCS 入门](MCS_OVERVIEW.md)，详细来源与维护规则见 [来源记录](MCS_SOURCES.md)。

## 桩端 SECC

| 厂商 | 型号 / 产品 | 本次能确认的内容 | 交付证据与待确认项 | 来源 |
| --- | --- | --- | --- | --- |
| Vector | vSECC.MCS | 厂商明确支持 MCS 和 10BASE-T1S，定位为桩端控制器 | 已有量产公告；具体交期和版本另询 | [产品](https://www.vector.com/en/product/vsecc-mcs/) · [量产公告](https://www.vector.com/en/company/press/press-releases/vector-launches-communication-controller-for-megawatt-charging-into-series-production/) |
| ADVANTICS | ADM-CS-SPCC | 官方文档明确 MCS、10BASE-T1S | 商城仍写预量产，不能概括成现货量产 | [技术文档](https://documentation.advantics.fr/adm-cs-spcc/introduction.html) · [商城状态](https://store.advantics.fr/charge-controllers/50-21-charge-station-controller.html) |
| 深圳吉瓦特 | TransX-SE-MCS | 专用 MCS 桩端型号；明确 10BASE-T1S、ISO 15118-20 | 官网已发布，可询价；量产日期与交期待确认 | [厂商产品页](https://www.szgigawatt.com/ProDetail.aspx?ProId=40) |
| 南京极充 / Schargenet | mSECC | 官方文章明确 ISO 15118-20 MCS、10BASE-T1S | 模块化配置，需确认所选物理通信模块及软件基线 | [官方产品文章](https://www.schargenet.com/article/msecc-an-intelligent-communication-platform-designed-for-the-second-generation-secc-systems-in-the-industry.html) |
| 杭州亿沐新能源 | EM-SECC-MCS | 官网产品中心明确列出 MCS 桩端型号 | 目录已列出；具体交期、固件和测试范围待确认 | [厂商目录](https://www.emobilitytech.cn/products.html) |
| 深圳宜能科技 | MCS System SECC/EVCC | 官网 MCS 产品族覆盖桩端与车端，明确 10BASE-T1S | 具体桩端订货型号与交付状态另询 | [厂商产品族](https://www.yineng9.com/en/product/29) |

## 车端 EVCC

| 厂商 | 型号 / 产品 | 本次能确认的内容 | 交付证据与待确认项 | 来源 |
| --- | --- | --- | --- | --- |
| ADVANTICS | ADM-CS-MEVC | 官方文档和商城明确 MCS 车端产品 | 已有目录与软件文档；功能和交期按版本核对 | [技术文档](https://documentation.advantics.fr/adm-cs-mevc/introduction.html) · [商城](https://store.advantics.fr/charge-controllers/51-20-ev-charge-controller-ccs.html) |
| Dropbeats | DB-EVCC-560 | 厂商页明确车端 MCS、10BASE-T1S、ID / CE | 官网已列出；量产日期与交期未确认 | [厂商产品页](https://www.drop-beats.com/products_detail/26.html) |
| chargebyte | Charge Control L MCS | 官方公告明确重型车辆侧 MCS 通信控制器 | 2026-04-29 公告为开放预订，后续交付状态另询 | [官方公告](https://chargebyte.com/artikel/chargebyte-at-act-expo-stand-alone-charge-controller-for-megawatt-charging-in-heavy-duty-vehicles) |
| 杭州亿沐新能源 | EM-EVCC-MCS | 官网目录明确 MCS、ISO 15118-20、10BASE-T1S | 目录已列出；具体固件和交付状态待确认 | [厂商目录](https://www.emobilitytech.cn/products.html) |
| 深圳宜能科技 | MCS System SECC/EVCC | 同一 MCS 产品族明确包含车端 | 具体车端订货型号与交付状态另询 | [厂商产品族](https://www.yineng9.com/en/product/29) |
| 迈宇新 | EVCC 充电控制模块（MCS） | 供应商专用页明确车端 MCS 和 10BASE-T1S | 尚缺独立订货编号与原制造商归属；按供应商产品记录 | [供应商产品页](https://www.maiyuxin.com/products-detail_mcs-evcc-charging-communication-controller.html) |

## 还需要补证的线索

| 厂商 / 线索 | 已有证据 | 目前结论 | 后续需要什么 |
| --- | --- | --- | --- |
| Dropbeats DB-SECC-602 | [CODICO 分销商公开条目](https://www.codico.com/de/db-secc-602-dc-evse-charging-controller-for-mcs) 列为 MCS 桩端产品 | 分销商线索，待厂商确认；不与上表的一手厂商证据混为一谈 | 厂商公开型号页、具体固件和供货说明 |
| Watt & Well EVI + EVIX-MCS | [公开 revAK 数据手册](https://wattandwell.com/app/uploads/EVI-Cx-Ax-datasheet.pdf) 包含扩展，但该修订写 MCS 仍在开发 | 保留为历史开发资料，当前交付状态未确认 | 修订日期晚于 2024-11 的产品状态或正式交付说明 |
| 凯迈 | 维护者提供的厂商线索；本次未取得能核对主体、型号的公众号原文 | **待核实**；不据此推断其没有 MCS 产品 | 准确公司名 / 公众号名、文章标题、日期、原文链接与型号 |
| 吉瓦特 MCS EVCC | 已确认 TransX-SE-MCS 是桩端；普通 TransX-EV / EV-Pro 不能自动算 MCS 车端 | 尚未确认 MCS 专用 EVCC | 明确写出 MCS、车端角色和通信链路的产品资料 |

## 这次整理修正的容易混淆项

- Charge Control L MCS 是车端控制器，按 EVCC 归类。
- 只写“支持 ISO 15118-20”或有普通 RJ45 网口，不能单独证明 MCS 车桩链路支持。
- 厂商具有 MCS 枪线、连接器或整桩，不自动证明其对外销售独立 SECC / EVCC。
- 官网发布、开放预订、预量产和量产公告分别保留，避免把不同交付状态合并。
- 吉瓦特本次依据是官网专用型号页；MCS 公众号发布原文尚未核实。凯迈继续保留为线索，不补造型号。

文中只包含原创简短摘要和外链，不附厂商规格书副本、公众号全文、标准或硬件设计。公开来源更新后，欢迎通过 Issue 或 PR 补充准确型号与证据。
