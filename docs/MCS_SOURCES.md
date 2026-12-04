# MCS 资料来源与更新规则

[English](MCS_SOURCES.en.md)

核对日期：2026-12-04。本仓库公开的是原创阅读笔记、简短事实摘要和来源索引。外部文章、规格书、商标、图片及标准仍属于各自权利人；本项目许可不授予这些外部材料的再分发权。来源详情保存在 [JSON 记录](data/mcs_controllers.json) 的 `sources` 中。

## 如何理解证据等级

| JSON 字段值 | 含义 | 能够支持的结论 |
| --- | --- | --- |
| `manufacturer_confirmed` | 已查看制造商官网型号、目录或官方文档 | 厂商公开声明了相应产品用途和功能 |
| `supplier_confirmed` | 已查看供应商自有产品页 | 供应商列出相应产品；原制造商和订货编号可能仍需核对 |
| `distributor_listing` | 有分销商公开条目 | 可作为线索，需要补制造商证据 |
| `historical_development_document` | 有历史开发版本资料 | 能确认某修订中的规划或开发状态，不能推断当前量产 |
| `unverified_lead` | 尚缺可核对的原始页面 | 只保留线索，不作有无产品判断 |

所有条目的 `independently_tested` 都是 `false`。本项目没有采购、运行或验证这些商业设备，也没有把厂商声明改写成测试通过。

## 本次使用的公开来源

下列是来源标题和访问入口，不是附件下载清单。对外发布时只提交本项目原创摘要及链接。

- **charin** — CharIN：[ Truck & Bus / MCS background ](https://www.charin.global/industries/truck-bus/)。
- **vector** — Vector：[ vSECC.MCS ](https://www.vector.com/en/product/vsecc-mcs/)。
- **vector-series** — Vector：[ Vector Launches Communication Controller for Megawatt Charging into Series Production ](https://www.vector.com/en/company/press/press-releases/vector-launches-communication-controller-for-megawatt-charging-into-series-production/)。
- **adv-spcc** — ADVANTICS：[ ADM-CS-SPCC technical data ](https://documentation.advantics.fr/adm-cs-spcc/introduction.html)。
- **adv-spcc-store** — ADVANTICS：[ Single Pistol Charge Controller ](https://store.advantics.fr/charge-controllers/50-21-charge-station-controller.html)。
- **adv-mevc** — ADVANTICS：[ ADM-CS-MEVC technical data ](https://documentation.advantics.fr/adm-cs-mevc/introduction.html)。
- **adv-mevc-store** — ADVANTICS：[ MCS Electric Vehicle Charge Controller ](https://store.advantics.fr/charge-controllers/51-20-ev-charge-controller-ccs.html)。
- **drop-secc** — CODICO：[ DB-SECC-602 DC EVSE Charging Controller for MCS ](https://www.codico.com/de/db-secc-602-dc-evse-charging-controller-for-mcs)。
- **drop-evcc** — Dropbeats：[ DB EVCC 560 ](https://www.drop-beats.com/products_detail/26.html)。
- **chargebyte** — chargebyte：[ Stand-alone Charge Controller for Megawatt Charging in Heavy-duty Vehicles ](https://chargebyte.com/artikel/chargebyte-at-act-expo-stand-alone-charge-controller-for-megawatt-charging-in-heavy-duty-vehicles)；页面日期 2026-04-29。
- **schargenet** — Schargenet：[ mSECC: An intelligent communication platform designed for the second-generation SECC systems in the industry. ](https://www.schargenet.com/article/msecc-an-intelligent-communication-platform-designed-for-the-second-generation-secc-systems-in-the-industry.html)；页面日期 2026-07-28。
- **wattwell** — Watt & Well：[ EVI-Cx-Ax datasheet revAK, revision 2024-11 ](https://wattandwell.com/app/uploads/EVI-Cx-Ax-datasheet.pdf)；所用文档修订 2024-11。
- **yineng** — 深圳宜能科技：[ MCS System SECC/EVCC ](https://www.yineng9.com/en/product/29)。
- **emobility** — 杭州亿沐新能源：[ 产品中心 / MCS 兆瓦超充 ](https://www.emobilitytech.cn/products.html)。
- **maiyuxin** — 迈宇新：[ EVCC充电控制模块MCS 兆瓦充电通信控制器 车载EVCC通信控制单元 ](https://www.maiyuxin.com/products-detail_mcs-evcc-charging-communication-controller.html)。
- **gigawatt** — 深圳市吉瓦特科技：[ TransX-SE-MCS ](https://www.szgigawatt.com/ProDetail.aspx?ProId=40)。
- **gigawatt-contact** — 深圳市吉瓦特科技：[ 联系我们 / 官方公众号入口 ](https://www.szgigawatt.com/Contact.aspx?ClassID=23)。


Watt & Well 条目仅保留公开规格书外链和该修订的开发状态，没有复制 PDF、接线图或参数表。Dropbeats 桩端条目使用分销商的公开产品名称作为线索；不镜像带保密标记的材料。

## 公众号核实情况

吉瓦特官网提供官方公众号入口，账号名为“吉瓦特充换电解决方案”。本次 MCS 型号的证据来自官网产品页，不冒充已经取得公众号 MCS 发布原文。凯迈缺少可核对的公司主体和文章正文，仍为待核实线索。

补充公众号来源时至少记录：账号名、文章完整标题、绝对发布日期、原文链接、公司主体、具体型号及原文声明的交付阶段。只有转载时要标明转载来源；无法打开正文就保留“未核实”，不依靠标题推断车端、桩端或量产状态。

## 怎样维护这份资料

`vendor_en`、`summary_en`、`notes_en` 及来源中的 `publisher_en`、`title_en` 是英文解释字段。两种语言共用 ID、角色、证据等级、交付阶段、来源 URL 与核对日期。同步更新中英文文档，不能因翻译把“待核实”改为“已验证”。

1. 更新 `docs/data/mcs_controllers.json`；每个产品使用稳定 `id`，只有明确证据才填写 `sides`，未知型号用 `null`。
2. 新来源写入 `sources`；产品只通过 `source_ids` 引用，避免同一来源在多个地方失去同步。
3. 同步 [厂商对照](MCS_CONTROLLERS.md)；交付阶段与技术能力分开描述，访问日期与文章日期分开记录。
4. 执行 `python tools/build_portal.py`、`python tools/check_repository.py` 及现有测试，重新生成白名单导出。
5. PR 说明发生变化的产品、旧结论、新证据与日期；若发现错误，保留必要更正记录。

未承诺外链永久可用，也没有将网页可访问等同于可再分发。新增资料须继续遵守 [公开范围](PUBLIC_SCOPE.md) 与 [第三方说明](../THIRD_PARTY_NOTICES.md)。
