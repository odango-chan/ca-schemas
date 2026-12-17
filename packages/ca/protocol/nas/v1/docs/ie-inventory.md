# PDU SESSION MODIFICATION REQUEST — 完整 IE Inventory

- 规范：3GPP TS 24.501 V19.6.2（官方档案 `24501-j62.zip` 发布日期 2026-03-23；
  内部读取快照 `24501-j62-ch8-ch9.docx`，sha256 `c9529ab7…ebcbcc`，导入日期 2026-11-16；
  见 `evidence/toolchain.json`）
- 消息：PDU SESSION MODIFICATION REQUEST（clause 8.3.7；消息类型 0xC9 / 201；方向 UE→network）
- 内容表：Table 8.3.7.1.1
- 编码格式依据：3GPP TS 24.007 V19.5.0 clause 11.2.1.1 / table 11.1
- 统计：**21 个信息元素 = 4 个 Mandatory 头字段 + 17 个 Optional IE**（重新逐行核对 Table 8.3.7.1.1，未沿用任何二手统计）
- 机器可读版本：`../ie-inventory.json`（测试直接与 descriptor 比对）

> IEI 为十六进制；长度均为“整个 IE”的八位组数（含 IEI 与长度字段），
> 与 Table 8.3.7.1.1 的 Length 列一致。Version 15.2.1 及更早版本的 UE 可能
> 用 IEI `7F` 发送 Mapped EPS bearer contexts（表注）：主 IEI `75` 与 legacy
> `7F` 以结构化 `(nas).alternate_iei` 关联，规则
> `R-MAPPED-EPS-LEGACY-IEI-7F`（kind `alternate-iei`）记录条件与 message type。

| # | IE 名称 | IEI | 格式 | 长度 | Presence | 嵌套结构 | 规范依据 | ProtoBuf 映射 |
|---|---|---|---|---|---|---|---|---|
| 1 | Extended protocol discriminator | — | V | 1 | M | 无（EPD=0x2E 表示 5GSM） | TS 24.501 §9.2；Table 8.3.7.1.1 | 字段 `extended_protocol_discriminator`（enum） |
| 2 | PDU session ID | — | V | 1 | M | 无 | §9.4；Table 8.3.7.1.1 | 字段 `pdu_session_identity` |
| 3 | PTI | — | V | 1 | M | 无 | §9.6；Table 8.3.7.1.1 | 字段 `procedure_transaction_identity` |
| 4 | PDU SESSION MODIFICATION REQUEST message identity | — | V | 1 | M | 无（消息类型 0xC9） | §9.7；Table 9.7.2；Table 8.3.7.1.1 | 字段 `message_type`（enum） |
| 5 | 5GSM capability | 28 | TLV | 3–15 | O | 位图：octet1 RQoS/MH6-PDU/EPT-S1/ATSSS-ST(4bit)/TPMIC；octet2 APMQF/SDNAEPC/RTPMMII/ATSSS-LL(2bit)/MPTCP/MPQUIC-UDP/MPQUIC-IP；octet3 MPQUIC-E/E8PCPDEI；octet4–13 spare | §9.11.4.1；§8.3.7.2；Table 8.3.7.1.1 | `FiveGsmCapability` |
| 6 | 5GSM cause | 59 | TV | 2 | O | 1-octet cause 值（enum，含 46 个已定义值；未知值按接收侧规则重映射） | §9.11.4.2；§8.3.7.3 | `FiveGsmCause` |
| 7 | Maximum number of supported packet filters | 55 | TV | 3 | O | 11-bit 数值（octet1 bit8 … octet2 bit6；octet2 bits5..1 spare；值域 17–1024） | §9.11.4.9；§8.3.7.4 | `MaxNumberOfSupportedPacketFilters` |
| 8 | Always-on PDU session requested | B（4-bit IEI） | TV（type 1） | 1 | O | IEI 占高半字节、APSR 占低半字节 bit1；bits2–4 spare | §9.11.4.4；§8.3.7.5 | `AlwaysOnPduSessionRequested` |
| 9 | Integrity protection maximum data rate | 13 | TV | 3 | O | 两个 1-octet 码点：UL/DL；0x00=64kbps、0x01=NULL、0xFF=full | §9.11.4.7；§8.3.7.6 | `IntegrityProtectionMaximumDataRate` |
| 10 | Requested QoS rules | 7A | TLV-E | 7–65538 | O | `QoS rule*`：QRI(1)+长度(2)+操作码/DQR/过滤器数(1)+packet filter list（按操作码 3 种变体）+ 可选 precedence + 可选 segregation/QFI；每个 packet filter：direction(2bit)+identifier(4bit)+长度(1)+components；每个 component：type(1)+定长 value；25 种 component type 全部建模 | §9.11.4.13；§8.3.7.7；§6.2.5.1.1.2 | `RequestedQosRules` → `QosRule` → `PacketFilter*`/`PacketFilterComponent` |
| 11 | Requested QoS flow descriptions | 79 | TLV-E | 6–65538 | O | `QoS flow description*`：QFI(6bit)+操作码(3bit)+E bit+参数个数；每个 parameter：identifier(1)+length(1)+contents；参数类型 5QI/GFBR UL/DL/MFBR UL/DL/Averaging window/EPS bearer identity 全部建模 | §9.11.4.12；§8.3.7.8；§6.2.5.1.1.4 | `RequestedQosFlowDescriptions` → `QosFlowDescription` → `QosFlowParameter` |
| 12 | Mapped EPS bearer contexts | 75（兼容 7F） | TLV-E | 7–65538 | O | `Mapped EPS bearer context*`：EBI(4bit)+长度(2)+operation(2bit)/E bit/参数个数(4bit)+EPS parameter list；每个参数 identifier(1)+length(1)+contents；contents 由 TS 24.301/24.008 定义（显式委托边界）；legacy IEI 7F 以 `alternate_iei` 结构化记录 | §9.11.4.8；§8.3.7.10；Table 8.3.7.1.1 NOTE | `MappedEpsBearerContexts` → `MappedEpsBearerContext` → `EpsParameter` |
| 13 | Extended protocol configuration options | 7B | TLV-E | 4–65538 | O | configuration protocol(1)+PCO units（protocol ID(2)+len(1)+contents）*+additional parameters（container ID(2)+len(1/2)+contents）*；两处内部长度宽度分别由 `R-EPCO-PROTOCOL-OPTION-LENGTH-WIDTH`（恒 1 字节）与 `R-EPCO-CONTAINER-LENGTH-WIDTH`（按 container ID 与方向 1/2 字节）声明；value 结构由 TS 24.008 §10.5.6.3A 定义。本消息为 MS-to-network：container `0023H`/`0024H` 是空 contents 的二字节长度 support indicator（`EpcoSupportIndicator`），不是 QoS rules / QoS flow descriptions value；`0041H` 为 Service-level-AA container | §9.11.4.6；§8.3.7.9；TS 24.008 §10.5.6.3/§10.5.6.3A | `ExtendedProtocolConfigurationOptions` → `ProtocolConfigurationOption` / `AdditionalParameter` |
| 14 | Port management information container | 74 | TLV-E | 4–65538 | O | 容器内容为 TS 24.539 §8 的 port management service message（显式委托） | §9.11.4.27；§8.3.7.11 | `PortManagementInformationContainer` |
| 15 | IP header compression configuration | 66 | TLV | 5–257 | O | ROHC profile 7 个 bit + spare + MAX_CID（2 octets，值域 1–16383）+可选 additional parameters type/container | §9.11.4.24；§8.3.7.12 | `IpHeaderCompressionConfiguration` |
| 16 | Ethernet header compression configuration | 1F | TLV | 3 | O | CID length 2 bit（00 未使用/01 7bit/10 15bit，11 解释为 7bit）；其余 spare | §9.11.4.28；§8.3.7.13 | `EthernetHeaderCompressionConfiguration` |
| 17 | Requested MBS container | 70 | TLV-E | 8–65538 | O | `multicast MBS session information*`：MBS operation(2bit)+session ID type(2bit)；session ID oneof：TMGI（内嵌 TS 24.008 §10.5.6.13 的 1-octet length of TMGI contents + 3-octet MBMS Service ID + 可选 3-octet MCC/MNC；外层 framing 由 `R-MBS-TMGI-SESSION-ID-LAYOUT` 可执行表达，仅 MBMS Service ID / MCC-MNC 值域委托且边界已知）或 IPv4/IPv6 source-specific multicast 地址 | §9.11.4.30；§8.3.7.14 | `RequestedMbsContainer` → `MulticastMbsSessionInformation` |
| 18 | Service-level-AA container | 72 | TLV-E | 4–65538 | O | `Service-level-AA parameter*`：type(=嵌入 IE 的 IEI,1)+length（由嵌入 IE 类型决定：type 1 的 A- 无长度字段、type 4 为 1 字节、type 6 为 2 字节，由 `R-SERVICE-LEVEL-AA-PARAMETER-LENGTH-WIDTH` 结构化声明）+value；嵌入 IE：Service-level device ID（UTF-8）、AA server address（IPv4/IPv6/IPv4v6/FQDN）、AA response（SLAR/C2AR）、payload type、payload、pending indication、service status indication | §9.11.2.10；§8.3.7.15；§9.11.2.11–.18 | `ServiceLevelAaContainer` → `ServiceLevelAaParameter` → 各嵌入 IE message |
| 19 | Non-3GPP delay budget | 73 | TLV-E | 6–65538 | O | `delay budget entry*`：2-octet 数值（0.5ms 单位）+PFPI/QFIPI flags+可选 QFI count/list+可选 packet filter list（复用 §9.11.4.13 结构）；clause 9.11.4.37 的 8-octet 最小长度与 table/figure 的 6-octet 冲突以结构化 `spec_conflicts` 记录，validator_treatment 为 DO_NOT_ENFORCE_PENDING_REVIEW | §9.11.4.37；§8.3.7.16 | `Non3gppDelayBudget` → `Non3gppDelayBudgetEntry` |
| 20 | URSP rule enforcement reports | 36 | TLV | 4–257 | O | `report*`：1-octet connection capability identifier 个数 + 相应个数的 identifier（coding 由 TS 24.526 Table 5.2.1 定义，显式委托） | §9.11.4.38；§8.3.7.17 | `UrspRuleEnforcementReports` → `UrspRuleEnforcementReport` |
| 21 | Non-3GPP device information | 7C | TLV-E | 7–65538 | O | PDU session type（3 bit，bits 3..1，码点 1/2/3/5）；`device*`：entry length(1)+identifier length(6bit)+identifier + 可选 connection information（按 PDU session type 为 IPv4/IPv6/IPv4v6/Ethernet 四选一；缺省表示请求 suspend） | §9.11.4.41；§8.3.7.18 | `Non3gppDeviceInformation` → `Non3gppDevice` → `*ConnectionInformation` |

## 核对说明

1. **数量复核。** 直接逐行读取 Table 8.3.7.1.1 得到 21 行；Free5GC v1.3.1
   `message.PDUSessModReq` 只声明 14 个 optional IE 字段，缺少 Non-3GPP delay
   budget（73）、URSP rule enforcement reports（36）、Non-3GPP device
   information（7C）三个 Rel-19 IE。详见 `free5gc-mapping.md`。
2. **格式与长度**是 TS 24.501 的格式列；value 部分长度由
   `ie-inventory.json` 的 `value_min/max_octets` 记录，测试校验
   `total = value + IEI(1/0) + LI(0/1/2)` 的算术关系。
3. **Type 1 IE**（Always-on PDU session requested）的 IEI 与 value 共用一个
   octet，因此总长度为 1；ProtoBuf 用 `iei_width_bits: 4`、`value_bits: 4` 与 bit
   坐标表达。
4. **非 3GPP device information 的 PDU session type**：规范表头与图均为 bits 3..1
   （bits 8..4 spare），码点 001/010/011/101 = IPv4/IPv6/IPv4v6/Ethernet（1/2/3/5），
   与 Table 9.11.4.11.1 的 PDU session type 编码一致。纯文本抽取会把合并单元格的
   bit 2 列重复、误读成 4 bit / 码点 6/7/9；本 schema 采用 3 bit 正确编码（独立复核
   修正项）。
5. **ePCO configuration protocol** 为 bits 3..1（3 bit），bits 4..7 spare、bit 8
   为 extension bit（TS 24.008 table 10.5.154）。
6. **QoS rule delete 语义**：delete existing QoS rule 的 packet filter list 为空；
   只有 modify-existing-and-delete-filters 使用 packet filter identifier list。
7. **Packet Filter 未简化。** 25 个 packet filter component type（0x01、0x10、
   0x11、0x21、0x23、0x30、0x40、0x41、0x50、0x51、0x60、0x70、0x80–0x8B、
   0x91）全部有独立 typed message；未知 component type 进入
   `UnknownPacketFilterComponent` 保留原始字节，而不是把整个 Packet Filter
   当作不透明字节数组。
8. **消息级条件出现规则**：17 个 optional IE 均带 `R-MODREQ-*` 条件规则，对应
   TS 24.501 8.3.7.2～8.3.7.18 的 "shall be included … if/when" 条件；规则只以
   id + 规范引用表达，不在 ProtoBuf 中实现逻辑。
9. **测试与证据**：`evidence/spec-bit-expectations.json` 是 CA 维护的、从规范文本/图表
   独立编码的位/枚举期望 fixture，`tests/test_nas_proto_schema.py` 的
   `SpecDerivedComparisonTests` 用它直接与 descriptor 对拍。整表抽取已按 Rights 方案 B
   从当前树删除；两项依赖整表的对拍（21 行 = 4 个 mandatory + 17 个 optional、
   Type/Reference 到 schema clause 的映射）只在本地指向 SHA-256 固定的外部 DOCX 时执行，CI 按设计跳过。
10. **规则注册表是 schema 的组成部分**：round-2 全量 833 条规则（schema 2.2.0、
    registry version 5；Phase A 时为 101 条、schema 2.1.0、registry version 4）定义在 `nas_rules.proto` 的
    `(nascodec.v1.nas_file).rules` 中，随 `evidence/nas_schema.descriptor.pb` 序列化；
    `conditional-rules.json` 是由 `scripts/generate_nas_proto.py` 从 descriptor
    生成的确定性投影，`--check` 逐字节校验，不是独立规则文件或第二套模型。
11. **编码规则不靠自然语言推断**：oneof discriminator 来源、alternate IEI、长度宽度
    都是 typed option 或结构化 rule payload；generator 不得解析 notes、summary 或
    字段名。
12. **Mandatory Header presence 策略**：4 个头字段是 proto3 implicit presence
    （无 `has_presence`），但 `(nas).presence = MANDATORY` 且消息级
    `mandatory_header_presence_policy` 明确要求 generator 无条件编码，不能用
    presence 或默认值判断是否发送。
