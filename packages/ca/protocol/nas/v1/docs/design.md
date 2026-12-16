# ProtoBuf as authoritative CA NAS schema — design and evaluation

本文件记录本轮技术验证的设计、ProtoBuf 表达力评估、限制与后续工作量。样例消息为
3GPP TS 24.501 V19.6.2 PDU SESSION MODIFICATION REQUEST（Table 8.3.7.1.1，共 21 个 IE）。

## 1. 目标与硬约束

- ProtoBuf 是 CA NAS 协议结构的**唯一权威定义源**；不引入独立 CA Protocol IR，不维护
  第二套 NAS IE 元数据模型。
- 3GPP TS 24.501 是唯一 NAS 语义依据；TS 24.007 用于核对 IE 基本编码格式。
  TMGI 外层框架按 TS 24.501 §9.11.4.30 引用 TS 24.008 §10.5.6.13；MBMS Service ID
  与 MCC/MNC 值域按 TS 24.008/TS 23.003 委托。Free5GC v1.3.1 只作为实现参考，
  不能反过来定义协议结构。
- 未来 NAS Codec Engine 的架构以 `ca-client-tools` Issue #60 / PR #61 为准：
  首选 DescriptorSet 驱动的 Runtime Interpreter；静态代码生成仅作为未来可选优化；
  ProtoBuf + Custom Options + FileDescriptorSet 是唯一权威 Schema；不增加 YAML
  Schema 或第二套 Protocol IR。本轮只同步文档，不实施 Codec Engine。
- 所有 NAS 专有编码事实（IEI、Type 1/2/3/4/6、TV/TLV/TLV-E、长度字段、位偏移、
  出现条件、编码顺序、规范条款）通过 ProtoBuf Custom Options 表达。
- 条件规则使用稳定 rule id + 规范引用，不在 ProtoBuf 中实现业务逻辑。
- 本轮不实现 NAS Encoder/Decoder，不替换 Free5GC，不修改已发布契约，不发布。

## 2. 为什么选择「ProtoBuf 结构 + Custom Options 元数据」

ProtoBuf 原生只描述"消息/字段/类型/字段号"，不描述：IEI、NAS IE 格式、长度字段宽度、
位级字段、mandatory/conditional、编码顺序、规范条款。三种方案比较：

| 方案 | 结构 | 编码元数据 | 生成端 | 问题 |
|---|---|---|---|---|
| A. ProtoBuf + Custom Options（本轮） | ProtoBuf | 扩展 options | protoc descriptor | 需要生成器解释 rule id；options 是 schema 的一部分，仍需治理 |
| B. 独立 YAML/JSON NAS IR | 手写 | 手写 | 自研 parser | 违反"不引入独立 IR"，且与 ProtoBuf 重复 |
| C. 直接用 ASN.1/自定义 DSL | 非 ProtoBuf | 原语 | 专用工具 | 无法复用 protoc/Python/Go 生态，偏离目标 |

方案 A 的核心优势：**结构、presence、oneof、enum、嵌套、重复列表**由 ProtoBuf 原生表达；
**NAS 专有编码事实**作为 descriptor 的扩展信息被 `protoc` 编译、被 `FileDescriptorSet`
序列化，因此生成器只需要 protoc descriptor，不需要额外的协议模型文件。

## 3. Custom Options 设计

`nas_options.proto` 定义三组扩展：

| 扩展点 | 选项 | 内容 |
|---|---|---|
| `FieldOptions` | `(nas)` | IEI、IEI 位宽（8/4）、format、TS 24.007 category、presence、编码顺序、LI 宽度、value min/max、bit_octet/bit_msb/bit_width、规范 clause/table、condition rule id、repetition、element layout rule id、count source field、value_source（wire/derived/delegated）、spec_delegation、oneof discriminator、variable_position/placement rule |
| `MessageOptions` | `(nas_ie)` | IE 的 3GPP 名称、规范版本、定义 clause/table、value 长度边界、重复规则、定义来源（被委托时） |
| `MessageOptions` | `(nas_message)` | 消息名称、clause/table、消息类型码、EPD、方向、significance、mandatory/optional IE 数量、schema version、字段号 ABI 策略 |
| `FileOptions` | `(nas_file)` | schema 版本、规范版本、字段号策略、IEI 映射策略 |

关键决策：

1. **IEI 不进入字段号。** 字段号是独立的 ABI 命名空间；IEI 只存在于 option 中。
   `test_field_numbers_are_not_ieis` 强制两者不相等，避免"把 IEI 当 field number"的
   错误设计。字段号 22–99、101–199 永久退役（不用于未来 IE），新 IE 从 200 起分配；protoc 会拒绝复用 reserved 字段号。
2. **IE 级元数据与出现级元数据分离。** IE 的固定属性（名称、clause、value 长度）在
   IE message 上；某条消息中的出现属性（IEI、format、presence、顺序）在消息字段上。
   同一个 IE message 被多条消息复用时，只有字段 option 不同。
3. **位级字段用 typed field + bit 坐标**，而不是把它们塞进 `bytes` 或一个 packed
   integer。例如 `AtsssSteering`（4 bit）、`QFI`（6 bit）、`maximum_number_of_supported_packet_filters`
   （11 bit）、`MAX_CID`、`ATSSS-LL`（2 bit）。坐标语义遵循 TS 24.007 的字段映射：
   `bit_octet` 是字段起始 octet（1-based），`bit_msb` 是字段最高位在首个 octet 的
   1-based bit 号（1=LSB，8=MSB；缺省为 8），`bit_width` 个 bit 从最高位向 bit 1
   消耗，超出首个 octet 时继续从下一 octet 的 bit 8 向 bit 1 消耗。因此 20-bit
   IPv6 flow label、12-bit VLAN VID、11-bit packet filter count、16-bit 长度/值字段
   天然跨 octet；验证器按该映射覆盖字段占用的全部 bit，不会把 `bit_width > 8`
   当作错误，也不会漏掉字段与后续 octet 中 fixed/spare bit 的重叠。fixed bit region
   保持单 octet 语义（`bit_width <= bit_msb`），跨 octet 的保留位按 octet 分别声明。
4. **列表元素框架用 layout rule。** 不同列表的元素前缀不同：QoS rule 是
   `QRI(1)+length(2)+...`，packet filter 是 `direction/id(1)+length(1)+...`，
   PCO unit 是 `protocol id(2)+length(1)+...`，Service-level-AA parameter 是
   `type(1)+length(1/2)+...`。不能用单一 `element_length_octets` 表达，因此用
   `element_layout_rule_id` 指向 `conditional-rules.json` 的稳定规则。
5. **oneof 用于互斥结构。** PacketFilterComponent 的 25 种 type、QoS rule 的
   packet filter list 三态、AdditionalParameter 的容器类型、Service-level-AA
   parameter 类型、MBS session ID 类型、Non-3GPP device connection information
   都用 oneof。discriminator（线上 type octet / parameter id / container id）
   记录在 option 中，而不是从 oneof 字段名反推；**discriminator 的来源**也结构化
   记录在 option 中（`discriminator_source_kind`/`_field`/`_message`），例如
   Service-level-AA server address 明确由 sibling 字段 `address_type` 选择，
   Non-3GPP device 的 connection information 明确由祖先消息的
   `pdu_session_type` 选择。字段名、notes、summary 都不得作为编码依据。
6. **未知内容可保留。** proto3 unknown fields 在 parse/serialize 中保留；此外
   消息提供 `unknown_information_elements`（IEI、format、length、value、
   wire_position）保留未来/未识别 IE。Packet filter component、PCO 容器、QoS flow
   parameter、EPS parameter、Service-level-AA parameter 也有 Unknown variant。
7. **不把"条件"写成业务逻辑。** 例如 QoS rule 的 precedence/QFI 是否出现取决于
   operation code（create/delete/modify 的多种子操作），schema 只声明
   `condition_rule_id`/`condition_spec_ref`；是否合法由未来 generator/validator 按
   TS 24.501 Table 9.11.4.13.1 实现。
8. **规则注册表是 schema 的组成部分。** round-2 全量 833 条规则（schema 2.2.0、
   registry version 5；Phase A 时为 101 条、schema 2.1.0、registry version 4）定义在 `nas_rules.proto` 的
   `(nascodec.v1.nas_file).rules` 中，随 FileDescriptorSet 一起序列化，因此 generator 只需要
   descriptor 一个输入。`conditional-rules.json` 由
   `scripts/generate_nas_proto.py` 从 descriptor 确定性生成并在 `--check` 中逐字节
   校对，是"可审阅投影"而不是独立规则文件或第二套协议模型。规则 registry 有
   `rules_registry_version`、文件级 `schema_version`、生成脚本与 CI 漂移门禁。
   长度宽度规则和 legacy IEI 规则携带结构化参数（默认宽度、按 discriminator/
   direction 的 case；primary/alternate IEI、message type），generator 不得解析
   summary。

## 4. 消息与 IE 的映射

- 一个 NAS 消息 = 一个 ProtoBuf message。
- 头字段 4 个（EPD、PSI、PTI、message type）是普通字段，`(nas).presence = MANDATORY`，
  `format = V`。
- 17 个 optional IE 是 `optional <IE message>` 字段，字段号 5..21；IEI、format、
  length indicator、presence、encoding_order 在字段 option 中。
- 每个 IE message 只描述 **value part**；IEI 与 LI 由消息级字段 option 描述并在未来
  由 codec generator 生成。这样 IE message 可以在不同消息/不同 IEI 下复用。

## 5. 复杂结构建模细节

| 结构 | 建模方式 | 说明 |
|---|---|---|
| 5GSM capability | 14 个 typed bit field + `spare_octets` | octet1/2 的每一个定义位独立建模；octets 4–13 以 typed octets 保留（未来 release 可能定义） |
| 5GSM cause | enum + open enum | 0x00 不是合法 cause；未知值按规范由接收侧重映射为 0x1F/0x6F，属于接收行为，不编码进 schema |
| Requested QoS rules | `RequestedQosRules.rules[]` → `QosRule` | QRI/长度/operation/DQR/count 为 bit field 或 octet field；packet filter list 用 oneof 表达 3 种线格式；precedence/QFI 是 variable-position trailer，用 placement rule 标识 |
| Packet filter | `PacketFilter` + `PacketFilterComponent` oneof | 每个 packet filter 是 `direction(2)+identifier(4)+length(1)+components`；每个 component 由 type octet + 定长 value 组成；所有 25 种 type 都有 typed message，value 布局逐项建模（IPv4 地址+mask、IPv6 地址+prefix、端口/端口范围、SPI、TOS+mask、flow label、MAC、VLAN VID、PCP/DEI、extended PCP/DEI、Ethertype、MAC range、(S)RTP MMII 等） |
| Requested QoS flow descriptions | `QosFlowDescription` + `QosFlowParameter` oneof | 参数 5QI / GFBR UL/DL / MFBR UL/DL / Averaging window / EPS bearer identity 全部 typed；共享 `QosFlowBitRate` 结构避免重复定义 |
| Mapped EPS bearer contexts | 完整外层容器 + typed parameter identifier + delegated contents | EBI/长度/operation/E bit/参数个数/EPS parameter list 全部建模；parameter contents 由 TS 24.301/24.008 定义，作为显式 delegation（不是静默简化） |
| ePCO | 完整容器 + 两类 list | configuration protocol（3 bit，bits 3..1）、PCO units（2-octet protocol id + 1-octet length + contents）、additional parameters（2-octet container id + 1/2-octet length + contents）；QoS rules/QoS flow descriptions/Service-level-AA 容器复用已定义 IE message；其他容器进入 Unknown variant |
| MBS container | 完整容器 + session ID oneof | MBS operation/type 为 bit field；TMGI 外层框架按 TS 24.501 §9.11.4.30（figure 9.11.4.30.3）引用 TS 24.008 §10.5.6.13（figure 10.5.154）表达：内嵌 1-octet length of TMGI contents（3 或 6）+ 3-octet MBMS Service ID + 可选 3-octet MCC/MNC，因此 framing 可执行（`R-MBS-TMGI-SESSION-ID-LAYOUT`）；仅 MBMS Service ID / MCC-MNC 值域按 TS 24.008/23.003 委托且边界已知；IPv4/IPv6 source-specific multicast 地址完整建模 |
| Service-level-AA container | 完整容器 + 7 个嵌入 IE message | type 字段即嵌入 IE 的 IEI；length 宽度按嵌入 IE 的 type 决定（rule）；7 种嵌入 IE 的结构分别建模 |
| Non-3GPP delay budget | 完整容器 + entry | 2-octet 数值、PFPI/QFIPI、QFI list；可选 packet filter list 的 wrapper 由 `R-PACKET-FILTER-LIST-LAYOUT` 结构化表达为 repeated `PacketFilter` + container-end；entry 布局 `R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT` 仍为 INCOMPLETE/fail-closed（既无 packet filter count 也无 per-entry length，多个 entry 拼接时边界不可推导） |
| URSP reports | 容器 + report | connection capability identifier 的编码由 TS 24.526 定义，显式 delegation |
| Non-3GPP device information | 容器 + device + connection oneof | PDU session type 3 bit（bits 3..1，码点 1/2/3/5）；device entry 长度/identifier 长度/identifier；connection information 按 PDU session type 四选一，字段出现条件用 rule id 表达；缺失表示 suspend |

## 6. 验证矩阵（对应任务 Phase D 的 10 项）

| # | 验证项 | 结果 | 测试 |
|---|---|---|---|
| 1 | ProtoBuf Schema 编译 | PASS | `SchemaCompilationTests.test_protos_compile_with_official_protoc` |
| 2 | 所有消息及嵌套字段 Descriptor 检查 | PASS | `DescriptorShapeTests`、`IeiCompletenessTests` |
| 3 | optional presence | PASS | `OptionalPresenceTests`（`HasField`；descriptor `has_presence`） |
| 4 | repeated absent / present-empty | PASS（IE 级）+ 明确限制（字段级） | `RepeatedPresenceTests` |
| 5 | oneof 互斥 | PASS | `OneofTests` |
| 6 | Enum | PASS（含 open enum 未知值保留） | `EnumTests` |
| 7 | Custom Options 可读取 | PASS | `CustomOptionTests` |
| 8 | NAS IEI 与编码元数据完整性 | PASS（21/21，与 `ie-inventory.json` 逐字段比对） | `IeiCompletenessTests`、`CustomOptionTests` |
| 9 | Python 生成代码 + IDE 类型检查 | PASS（protoc 37.0 + pyright 1.1.414，0 error/0 warning） | `PythonTypeTests`、`evidence/pyright-report.json` |
| 10 | 与 TS 24.501 逐项一致 | PASS（静态逐项核对；见 inventory 表与规范缺陷记录） | inventory + 文档评审 |

**明确区分：** 上述 1–10 是 ProtoBuf 结构与元数据验证。**没有** NAS 二进制编码验证；
`NasCodecBoundaryTests` 与 `evidence/conformance.json` 明确 `nas_binary_encoding:
NOT_IMPLEMENTED`。

## 7. ProtoBuf 表达力评估

### 能自然表达

- 消息、嵌套 message、repeated、optional、oneof、enum、未知字段保留。
- 位级字段：用 typed field + custom option 位坐标；protobuf 值本身是整数/bool，
  codec generator 负责位打包。
- 条件出现、长度字段宽度、列表元素框架：用稳定 rule id + 规范引用；schema 只声明
  "这里有规则"，不实现规则。
- 版本化 ABI：字段号独立于 IEI、reserved 区间、unknown fields。
- 多语言生成：同一 descriptor 可生成 Python/Go/C++/Java。

### 不能自然表达（需要在 generator/validator 层解决）

1. **repeated 字段的 absent vs present-empty**：ProtoBuf 自身无法区分（wire 上都为空）。
   IE 级通过 `optional` message wrapper 保留；IE 内部若存在"合法的空列表"且无其他字段，
   需要额外 presence 标记。
2. **跨字段的编码顺序**：ProtoBuf 不保证不同字段间的序列化顺序。NAS 语义不要求
   IE 间顺序（TS 24.501 §9.1.1 只限制重复），但字节级 re-encode 需要生成器按
   `encoding_order` 输出 canonical 顺序；未知 IE 用 `wire_position` 保留原始位置。
3. **由 sibling 字段决定的条件**（operation code → packet filter list 变体 / precedence
   / QFI、QFIPI → QFI list、I4API → IPv4 address、payload type → payload）：
   ProtoBuf 的 oneof 只能表达互斥，不能表达"必须选哪一个"；需要在 validator 中实现。
4. **计数与列表长度一致性**（number_of_packet_filters、number_of_parameters、
   number_of_qfis、number_of_eps_parameters、number_of_connection_capability_identifiers）：
   ProtoBuf 可以同时存计数和 repeated list，但一致性必须由 validator/generator 保证；
   `count_source_field` 记录关联关系。
5. **长度字段与元素长度计算**：value 长度、LI、每个元素长度都是派生值；ProtoBuf
   有 `value_source: derived` 标记，但没有自动计算。codec generator 负责计算并回填。
6. **半字节 IEI / type 1 IE**：ProtoBuf 没有半字节类型，用 `iei_width_bits: 4` +
   bit 坐标表达；编码仍由 generator 完成。
7. **规范委托结构**：TS 24.008/24.301/24.539/23.003/24.526 定义的结构不能也不应
   全部塞进 NAS IE schema；用 typed octets + `spec_delegation` 明确边界。

### 结论

ProtoBuf **能够**作为 NAS 结构的权威 schema：结构、presence、嵌套、互斥、枚举、位级
字段、版本化 ABI 都有明确表达方式；NAS 专有编码事实可以作为 descriptor 扩展被携带。
但它**不是** codec，也不是约束语言：条件规则、长度计算、位打包、canonical 顺序必须由
**从 descriptor 生成的 codec generator/validator** 实现。这正是下一阶段的工作。

## 8. 距离自动生成 NAS Codec 还缺什么

建议的生成器输入：`FileDescriptorSet`（本包 `evidence/nas_schema.descriptor.pb`，
已包含 Phase A 的结构化规则注册表；不需要额外读取 `conditional-rules.json`）。生成器需要：

1. **IE registry / wire table**：从 message/field options 生成
   `(message type, IEI) → (format, LI width, min/max, order, IE message)` 表；
   处理 4-bit IEI、legacy IEI alias（7F→75）、unknown IEI 跳过规则。
2. **Encoder**：按 `encoding_order` 输出 imperative + non-imperative 部分；计算 LI、
   value 长度、元素 count、嵌套 length；处理 oneof discriminator 的线上 type octet；
   实现 conditional rules（rule id 的可执行语义）。
3. **Decoder**：按 IEI 分派 IE message；处理未知 IEI 跳过与 `unknown_information_elements`；
   unknown enum/unknown component/unknown container 的保留；长度边界校验。
4. **Validator**：mandatory IE、conditional rule、count/list 一致性、位 spare 值、
   长度范围、oneof 条件一致性。ProtoBuf schema 本身不做这些。
5. **Conformance vectors**：用真实 NAS 十六进制向量（例如 0xC9 消息）验证
   encoder/decoder；本轮没有 NAS 向量测试，这是一个明确的后续门槛。
6. **Go 类型 + Validator 生成**：同一 descriptor + `protoc-gen-go`；rule 引擎用 Go 实现。
7. **Registry 治理**：ca-schemas 需要新增 protobuf package kind、descriptor 编译/漂移
   gate、generated-code 漂移 gate、protoc 版本 pin；否则不能作为正式 package 发布。

## 9. 推广到 Establishment / Release / 5GMM

- **PDU Session Establishment Request / Release Request**：大部分 IE message 可直接复用
  （QoS rules、QoS flow descriptions、ePCO、5GSM capability、cause、Mapped EPS bearer
  contexts、Session-AMBR 等），只需为各自消息新增 `PduSessionEstablishmentRequest` /
  `PduSessionReleaseRequest` message 与 IE occurrence options；新增 IE（如 PDU session
  type、SSC mode、Session-AMBR、PDU address）按同样模式加入 `nas_5gsm_ies.proto`。
- **5GMM**：消息类型、header（security header type、MAC、sequence number）、IE 家族都不同，
  应新建 `nas_5gmm.proto` / `nas_5gmm_ies.proto`，复用 `nas_options.proto` 的元数据词汇，
  不把 5GMM IE 混入 5GSM 文件。
- **NGAP**：保持 ASN.1/APER 为权威源，不转换为 ProtoBuf；可以复用 descriptor 驱动的
  生成/诊断/证据机制，但不共用 NAS IE schema。
- **Provider / Codec**：本 schema 是协议结构源；Provider 的 Codec Result 仍是独立发布契约。
  未来可由本 schema 生成内部 codec，再由 Provider 包装为公开 Capability/Callable，但本轮
  不触碰 ca-client-tools 当前的 Provider 3.0.0 candidate（其 README 明确为 candidate，未 release/tag）。

## 10. 与 Free5GC / Open5GS 的关系

- Free5GC v1.3.1 是当前 Codec 的实现基线，但不是规范权威。其 `PDUSessModReq` 覆盖
  14/17 optional IE，且 Mapped EPS bearer contexts / Port management container 以
  `[]byte` 透传，5GSM capability 只实现部分位；本轮 schema 以 TS 24.501 为准补全，
  详见 `free5gc-mapping.md`。
- Open5GS 可作为交叉参考，但本轮未将其作为结构依据；原因是规范原文（TS 24.501
  R19.6.2）已经完整可用，避免以实现反推协议。

## 11. 判定

**结论：ProtoBuf + Custom Options 可以作为 CA NAS 的长期权威 Schema 基础。**
它把"协议结构"和"NAS 编码事实"统一在一个可编译、可生成多语言类型、可被 descriptor
消费的源里，不需要独立 IR。但它目前只完成了"结构 + 元数据 + Python 类型/IDE 验证"；
距离自动生成可用的 NAS Codec 还缺：条件规则引擎、长度/顺序/位打包 codec generator、
真实 NAS 向量 conformance、Go 生成与 Validator、以及 ca-schemas 的 protobuf 治理
扩展。这些是下一阶段可分解、可验收的工作，而不是 schema 表达力的阻塞项。

## 12. 独立复核后的修正（2026-12-10）

两份独立复核（协议规范复核、工程/治理复核）发现了真实缺陷，已逐项修正：

1. **ePCO configuration protocol 位宽**：由 4 bit 改为 3 bit（TS 24.008 table
   10.5.154 "Bits 3 2 1"，bits 4..7 spare）。
2. **Non-3GPP device information PDU session type**：由误读的 4 bit / 码点
   6/7/9 改为 3 bit / 码点 1/2/3/5；原 README 的"规范缺陷"主张撤回，改为记录
   "纯文本抽取把合并单元格的 bit 2 列重复，导致 4 bit 误读"。
3. **Maximum number of supported packet filters**：由 10 bit 改为 11 bit（第二
   value octet 的 bits 8..6 属于字段；值域 17..1024 也要求 11 bit），并新增
   `value_min/value_max` 数值域元数据。
4. **QoS rule delete 语义**：delete existing QoS rule 的 packet filter list 为空；
   只有 modify-existing-and-delete-filters 使用 packet filter identifier list。
   规则 `R-QOSRULE-PACKET-FILTER-LIST-VARIANT` 与注释同步修正。
5. **(S)RTP MMII entry 缺 1 字节 length**：每个 entry 首字段新增
   `length_of_value_part`，后续 presence 位/字段 bit_octet 全部后移 1 字节。
6. **消息级条件出现规则缺失**：为 17 个 optional IE 增加 `R-MODREQ-*` 条件规则
   （对应 TS 24.501 8.3.7.2～8.3.7.18 的 "shall be included … if/when" 条件），
   条件仍以 rule id + 规范引用表达，不在 ProtoBuf 中实现逻辑。
7. **ePCO additional parameter 长度宽度方向性**：明确两字节长度只适用于规范
   NOTE 规定的方向/container 组合；本消息是 UE→network，0023H/0024H 为 1 字节，
   0041H/0051H/0056H 为 2 字节。
8. **QoS flow description EPS bearer identity 方向禁令**：增加规则
   `R-QFD-EPS-BEARER-IDENTITY-MO`（UE 不得在 MO 5GSM 消息中包含该参数），示例
   不再使用该参数。
9. **测试可信度**：当时新增由规范文本/图表独立编码的整表 fixture
   `evidence/spec-table-8.3.7.1.1.txt` 与 `evidence/spec-bit-expectations.json`；
   按 owner 选择的 Rights 方案 B，整表 fixture 已从当前树删除。
   `spec-bit-expectations.json` 仍保留为 CA 维护的位/枚举期望并在 CI 对拍。
   两项 table-backed 对拍改为本地从 SHA-256 固定的外部 DOCX 临时生成，CI 无外部源时跳过；
   reserved 字段号复用失败、generated-code/descriptor 字节级漂移、
   `.gitattributes` 二进制保护等测试继续保留.
10. **工程/治理修正**：reserved 区间语义改为"永久退役、新 IE 从 200 起"（protoc
    会拒绝复用）；补充 rights/license 声明、未注册例外说明、provisional 目录说明；
    Pyright/CI 环境声明分离；移除绝对路径；补充 `.gitattributes` 二进制保护。
11. **ABI 冻结时点**：顶层消息字段号（1–21、100）在本分支冻结；嵌套 IE message 的
    字段号在注册前允许随结构修正调整（本分支无消费者、未注册、未发布），注册时
    一次性冻结并建立 golden。修正过程中嵌套消息字段号确实调整过（例如 RTP MMII
    entry 增加 length 字段、Unknown 系列增加字段），因此 PR 历史 squash 为单 commit，
    避免把"修正前字段号"误读为已冻结 ABI。

修正后的复核结论：本包可继续作为 ProtoBuf 表达力的技术验证；但在完成上述条件
规则生成器、真实 NAS 向量 conformance 与 registry 治理前，仍不能宣称"已实现的
权威 Codec"或"可发布 package"。

## 13. 第二轮独立复核整改（2026-12-10）

第二轮独立复核（P1/P2）针对"能否成为长期权威 Schema 的基础"提出元数据、规则
定义、Registry 与证据层面的缺陷。逐项处理如下；所有结构性断言都有对应
Descriptor 测试（`tests/test_nas_proto_schema.py`）。

### 13.1 P1-02 结构化编码元数据

1. **`alternate_iei` 结构化。** `NasFieldMetadata` 新增
   `repeated NasAlternateIei alternate_iei`；Mapped EPS bearer contexts 的
   `0x7F` 通过该 option 明确关联到主 IEI `0x75`，规则
   `R-MAPPED-EPS-LEGACY-IEI-7F`（kind `alternate-iei`）携带 primary/alternate
   IEI、位宽与 message type。legacy codepoint 不再只存在于 notes。
2. **oneof discriminator 来源结构化。** 新增
   `discriminator_source_kind`（`WIRE_TYPE_OCTET` / `SIBLING_FIELD` /
   `ANCESTOR_FIELD` / `EMBEDDED_IEI`）、`discriminator_source_field`、
   `discriminator_source_message`；8 个 oneof 的每个成员都声明来源。
3. **ServiceLevelAaServerAddress 显式由 `address_type` 选择。** address oneof
   的 4 个成员使用 `NAS_DISCRIMINATOR_KIND_SERVICE_LEVEL_AA_SERVER_ADDRESS_TYPE`
   + `SIBLING_FIELD`/`address_type`；测试逐字段断言。
4. **独立 `length_width_rule_id`。** 不再用 condition rule 表达长度宽度；
   ePCO PCO unit、ePCO container、Service-level-AA parameter 的长度字段各自
   指向 kind `length-width` 的规则。
5. **ePCO 内部长度 1/2 字节。** `R-EPCO-CONTAINER-LENGTH-WIDTH` 携带 16 个
   结构化 case：network-to-MS 的 0023H/0024H/0030H/0031H/0032H/0041H/0051H/
   0056H 为 2 字节；MS-to-network 只有 0041H/0051H/0056H 为 2 字节，其余默认
   1 字节。`R-EPCO-PROTOCOL-OPTION-LENGTH-WIDTH` 固定 1 字节。
6. **Service-level-AA parameter 长度 0/1/2 字节。**
   `R-SERVICE-LEVEL-AA-PARAMETER-LENGTH-WIDTH` 的 case：A-（0AH）无长度字段
   （`NONE`），10H/20H/30H/40H/50H 为 1 字节，70H 为 2 字节。

**约束：** 新增/修正的编码事实全部是 typed option 或结构化 rule payload；
generator 不得解析 notes、summary 或字段名。

### 13.2 P1-03 规则定义统一

- 规则注册表不再只存在于 `conditional-rules.json`：当时 55 条规则定义在
  `nas_options.proto` 的 `(nas_file).rules`（round-2 起在 `nas_rules.proto` 的 `(nascodec.v1.nas_file).rules`），进入 `FileDescriptorSet`
  （Phase A 后扩展为 101 条并升级到 registry version 4 / schema 2.1.0；round-2 全量为 833 条 / registry version 5 / schema 2.2.0，见 §16 与 `full-schema-20261215.md`）；
  `conditional-rules.json` 是生成投影，带 `schema_version`、
  `registry_version`、`authoritative_source` 与 `generation` 信息。
- 漂移门禁：`scripts/generate_nas_proto.py --check` 同时校验 generated
  Python/.pyi、descriptor 与 JSON 投影。CI 运行证据：GitHub Actions run
48530205903（commit a83c939）中 job `nas-proto-schema` 成功完成 protoc 37.0
安装（sha256 校验）、`--check` 与 NAS schema 门禁；本地命令证据单独记录在
`evidence/commands.md`。
- `README.md`、`design.md`、`nas_options.proto`、`conditional-rules.json` 对
  "注册表是 Schema 组成部分"的表述统一。
- 未引入独立 CA Protocol IR，也未创建第二套 NAS IE 定义。

### 13.3 P1-01 / P1-04 权利与 Registry

- `rights_status` 保持 `review-required`；owner 已选择 Rights 方案 B：当前树删除整表 fixture，
  本地从 SHA-256 固定的外部 DOCX 生成临时对照数据，CI 跳过两项依赖该外部源的测试。
  旧 fixture 仍存在于此前公开提交历史；本次未改写历史，也未声称任何权利已获批准.
- 新增 `docs/registry-protobuf-extension.md`：在现有
  `catalog/schema-package.schema.yaml`、`package-artifact-lock.schema.yaml`
  上给出 protobuf contract kind / document kind / artifact lock / drift gate
  的最小扩展建议；本包仍不注册、不发布。

### 13.4 P2 与 CI

- Maximum number of supported packet filters 注释由 10-bit 修正为 11-bit
  （8 + 3 bit），并保留 value_min/value_max 与规范化断言。
- TS 24.501 V19.6.2 官方档案发布日期（2026-03-23，3GPP FTP `24501-j62.zip`）
  与 OpenAMSM 内部快照导入日期（2026-11-16）分开记录在 `toolchain.json`；
  两者字节不同、sha256 不同。
- Non-3GPP delay budget 最小长度冲突改为结构化 `spec_conflicts` 记录，
  `validator_treatment = DO_NOT_ENFORCE_PENDING_REVIEW`，严格 Validator 不得
  把争议值当作无条件结论。
- Mandatory header 的 ProtoBuf presence 策略写入 `(nas_message)` 并加测试：
  4 个头字段是 proto3 implicit presence，generator 必须无条件编码。
- Type/Reference 到 schema clause 的映射断言保留为本地可选测试：只有提供哈希匹配的外部 DOCX 时执行；CI 不配置外部源时明确跳过。`spec-bit-expectations.json` 中的位/枚举断言仍在 CI 执行.
- Free5GC mapping 增加 Maximum number of supported packet filters 的
  **Encode 缺陷**：`MarshalBinary` 只输出一个 value octet 且 struct 字段为
  `uint8`，无法表示 17..1024，规范要求两个 value octet。
- CI 固定 protoc 37.0（下载 + sha256 校验），执行 ProtoBuf 编译、
  `generate_nas_proto.py --check` 与 NAS 测试；Pyright 仍为本地门禁，文档与
  conformance 明确区分"本地结果"与"CI 结果"。


## 14. Rights 方案 B 的落实边界（2026-12-11）

- 当前 Git 树不再包含 `evidence/spec-table-8.3.7.1.1.txt`，不提交由该规范表格生成的 JSON/TXT 对照文件。
- `scripts/generate_nas_spec_fixture.py` 从外部提供的 OpenAMSM pinned DOCX 中按标题 `Table 8.3.7.1.1:` 定位表格（不使用硬编码 table index），先匹配 `toolchain.json` 中的 SHA-256，再校验 4 个 mandatory + 17 个 optional 共 21 行及首尾名称。
- 生成物是临时 JSON，只允许写到仓库目录之外；脚本不下载、复制或保存外部 DOCX。
- `CA_NAS_SPEC_SOURCE_DOCX` 未设置时，两个依赖该表的测试跳过；IE inventory/descriptor、bit/enum、结构规则及其他 schema 测试仍照常运行。
- `rights_status` 继续为 `review-required`。删除当前树中的文件不等于权利批准，也不清除先前公开 commit、PR refs、fork 或缓存中的历史字节。
- PR CI run `48695488331`（commit `8b12230`）的 `nas-proto-schema` 与 `registry` job 均 PASS；该 commit 的 CI 形态为 83 项测试（81 passed + 2 项外部 DOCX 对拍按设计跳过）。第三轮规范复核整改后的 CI 证据：run `48708179689`（commit `4f1c58d`）两个 job 均 PASS，`nas-proto-schema` 为 90 项测试（88 passed + 2 skip），`registry` 为 189 项测试（10 skip）；详见 §15.4。
- 表格对拍已在本地用 SHA-256 固定的 OpenAMSM DOCX 实际执行并通过（`SpecDerivedComparisonTests`：8 tests OK，覆盖 21 行 = 4 M + 17 O 与 descriptor 的一致性、21 行 Type/Reference 条款映射），证据见 `evidence/commands.md` §1b；该结果标注为本地结果，不是 CI 结果。
- 规范来源核验（2026-12-11）：官方 3GPP `24501-j62.zip` 重新下载后 sha256 `ac94ed96…757d9d`、内层 `24501-j62.docx` sha256 `b21fa8f2…819eaa` 均与 `toolchain.json` 一致；官方 DOCX 中由标题定位的表 8.3.7.1.1 的 22 行与 OpenAMSM 快照 table 45 逐行相同（`evidence/commands.md` §1c）。
- 本轮不改写公开历史、不改变仓库可见性、不合并、不转 Ready、不发布、不打 Tag。

## 15. 第三轮独立复核与整改（2026-12-11）

在 Rights 方案 B 实施后的 head `8b12230` 上进行了两次独立复核（协议规范复核、
工程/治理复核），复核以真实 DOCX、descriptor、代码与 CI 为依据，不直接采信实现者文档。

### 15.1 复核结论

- 协议规范复核：**CHANGES_REQUIRED**。P1：ePCO additional-parameter container ID
  `0023H`/`0024H` 在 MS-to-network 方向（本消息方向）是"two-octet length support
  indicator"（contents 为空、length 为 0），原模型却无条件把它们建模为 QoS rules /
  QoS flow descriptions 的 value part。其余检查（21 行 IE 对照、Type/Reference 条款、
  bit/枚举与嵌套结构）均通过；另有 P2 项：Non-3GPP device 的 IPv6 address/prefix 未用
  oneof 表达互斥、DOCX 对拍只覆盖 17 个 optional 行、mandatory 值域字段缺少断言、
  bit/enum 期望仍为 CA 静态文件、element-layout 规则缺少结构化 payload。
- 工程/治理复核：工具链能力 **PASS**（真实编译、真实漂移门禁、无 mock/skip 造假、
  CI 真实执行、PR OPEN+Draft、rights 状态与范围未变）；但 head 上的 evidence 未指向
  最新 CI run/commit 且存在过期计数，属 **CHANGES_REQUIRED** 的证据可追溯性问题。

### 15.2 本轮整改

1. **ePCO 方向性（P1）**：`AdditionalParameter` 的 `0023H`/`0024H` 改为显式的空
   `EpcoSupportIndicator` oneof 成员（MS-to-network support indicator，contents 空、
   length 0）；network-to-MS 的 value 形式不再被误声明，未建模的 container 由
   `UnknownAdditionalParameter` 保真。见 README §"Specification facts" 12。
2. **Non-3GPP device IPv6 互斥（P2）**：`Ipv6ConnectionInformation` 与
   `Ipv4v6ConnectionInformation` 的 IPv6 address / prefix 改为由 `I6ATI` / `I6APPI`
   sibling 字段选择的 oneof，新增结构化 discriminator kind
   `NAS_DISCRIMINATOR_KIND_IPV6_ADDRESS_OR_PREFIX`；新增互斥 round-trip 测试。
3. **DOCX 对拍覆盖（P2）**：fixture 生成器改为按标题定位表格，并校验 4 M + 17 O
   共 21 行；两项 table-backed 测试现在覆盖全部 21 行（含 4 个 mandatory header 字段的
   Type/Reference 条款），不再只覆盖 17 个 optional 行。
4. **mandatory 值域断言（P2）**：新增测试断言 Integrity protection maximum data rate
   的两个值域八位组虽用 proto3 optional 承载，但 `(nas).presence` 必须为 MANDATORY。
5. **证据可追溯性**：CI run/commit、测试计数（90 NAS / 189 全仓）、本地 DOCX 对拍结果、
   已删除 fixture 的引用、官方归档重校验（§1c）统一更新；见 `evidence/commands.md`、
   `evidence/conformance.json`、`evidence/toolchain.json`。
6. **Pyright 证据**：整改后重新运行 pyright 1.1.414（9 files，0 error / 0 warning），
   更新 `evidence/pyright-report.json` 与 `evidence/pyright-raw.json`（仍为本地 gate）。

### 15.3 记录但本轮不实施的限制（超出本轮可信性验证范围）

- `element-layout` 规则仍只有 free-form summary，没有结构化 element-size/framing
  payload（URSP connection-capability identifiers、TMGI 等需要 generator 解析规则
  文本）。这属于下一阶段 codec generator 的设计范围，本轮记录为已知限制；
  **Phase A（§16）已关闭该限制**：element-layout 现在携带结构化 payload，TMGI 与
  URSP connection-capability identifier 的 framing 均由结构化规则表达。
- `spec-bit-expectations.json` 的位/枚举期望仍是 CA 维护的静态文件，只与 descriptor
  对拍；把它也改为从 DOCX 派生属于验证框架扩展，本轮不做，作为已知限制记录。
- 复评审（2026-12-11）：协议规范复核与工程/治理复核均给出 **PASS**；复评审发现的唯一残余 P2 是本轮整改引入的错误子条款引用（24.008 没有 10.5.6.3A.1/.2，正确为 clause 10.5.6.3A、table/figure 10.5.6.3A.1），已在提交 `4f1c58d` 更正并重新生成 descriptor/pb2；无 wire 或断言变化。
- 上述限制不改变本轮结论：结构、IEI/format/length/presence/clause 与高风险嵌套位域
  已由真实 DOCX 对拍与独立复核覆盖；ProtoBuf 仍不是 NAS codec。

### 15.4 整改后的验证结果

- 本地（Windows，pinned protoc 37.0 + 外部 SHA-256 固定 DOCX）：NAS 模块
  `tests.test_nas_proto_schema tests.test_nas_spec_fixture` **90 tests OK（skipped=0）**，
  全仓 `unittest discover -s tests` **189 tests OK（skipped=6）**；
  `generate_nas_proto.py --protoc <protoc> --check` **OK**；`validate_registry.py` **PASS**；
  pyright 1.1.414 **0 error / 0 warning**（本地 gate，非 CI）。
- CI（GitHub Actions run `48708179689`，commit `4f1c58d`）：`nas-proto-schema` job
  SUCCESS（pinned protoc 安装 + 漂移门禁 + 90 项 NAS 测试，88 passed + 2 项外部 DOCX
  skip）；`registry` job SUCCESS（189 项测试，10 skip；manifest/catalog/lock/portal 门禁）。
  证据记录在 `evidence/conformance.json` 与 `evidence/commands.md` §1a/§1b。
- 外部 DOCX 未在 CI 配置或缓存；两项表格对拍仍只在本地带外部源时执行，文档不把它
  表述为 CI 结果。



## 16. Phase A 可执行规则改造（2026-12-11）

PR #39 的可信性验证之后，Phase A 的目标是让 ProtoBuf FileDescriptorSet 真正具备驱动通用
NAS Codec 的条件。本轮改造与验证结果见
[`phase-a-rule-readiness.md`](phase-a-rule-readiness.md)，要点：

1. `nas_options.proto` 新增 4 类结构化规则（count、length-derivation、consistency、
   delegated-structure）以及 condition / element-layout / placement 的机器可解释
   payload；规则注册表从 55 条扩展到 101 条（registry version 4，schema 2.1.0）；
   round-2 全量随后扩展到 833 条（registry version 5，schema 2.2.0）。
2. 每个 field/message option 引用的规则都必须是已注册、kind 匹配且 payload 完整的规则；
   条件规则必须为引用它的字段提供 binding；布局步骤必须解析到真实字段、oneof、嵌套
   布局规则和 count/length 规则；计数与长度推导必须给出计算来源和方式；delegated
   规则必须给出归属规范、边界种类与 `boundary_known`。
3. 未建模的 spare/fixed bit 通过新的 message option `(nas_wire).fixed_bit_regions`
   显式声明；修正了 VLAN VID（12 bit）与 IPv6 flow label（20 bit）的载波位宽记录。
4. `scripts/validate_nas_rules.py` 是规则验证器：校验版本、kind、payload、引用完整性
   与 0xC9 可达规则覆盖，并生成/校验 `evidence/rule-coverage-0xc9.json`。
5. `evidence/nas_schema.descriptor.identity.json` 记录 descriptor 的规范化 SHA-256、
   schema/registry 版本、schema 身份、每个 `.proto` 的 SHA-256 与生成器身份；摘要
   存放在 side-car 中，避免自引用。
6. **Phase A 历史结论**：0xC9 结论：101/101 规则均有结构化元数据并可从 0xC9 到达；其中 68 executable、
   17 executable-with-context、14 delegated-with-known-boundary、2 incomplete。
   round-2 全量为 833 条规则，0xC9 可达 108 条（74/16/16/2，见 `full-schema-20261215.md` §4）。
   2 条 incomplete 中只有 1 条是 known wire gap（non-3GPP delay budget packet
   filter list 边界，`R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT`），
   `known_wire_metadata_complete = false` 仅由它决定；另 1 条为
   forward-compatibility 的 unknown packet filter component。因此本阶段**不能**
   声称仅凭 descriptor 即可完整表达 0xC9 的全部合法 wire 值；剩余差距见 Phase A
   文档。
7. Phase A 独立复核整改（P1-01/P1-02/P1-03、P2-01/P2-02/P2-03）后的最终形态：
   - **TMGI（P1-01）**：此前"TMGI 边界不可判定"的结论有误。TS 24.501 §9.11.4.30
     （figure 9.11.4.30.3）规定 TMGI 按 TS 24.008 §10.5.6.13 "从 octet 2 开始"
     编码，figure 10.5.154 的 1-octet "length of TMGI contents" 因此位于内嵌
     TMGI 的 octet 2，后接 3-octet MBMS Service ID 与可选 3-octet MCC/MNC
     （octets 6..8；octet 6 出现则 octets 7、8 必须出现），contents 长度为 3 或
     6。`R-MBS-TMGI-SESSION-ID-LAYOUT` 变为 EXECUTABLE，`R-DELEGATED-TMGI` 为
     MBMS Service ID 值域的已知边界 DELEGATED 规则，新增
     `R-LENGTH-TMGI-CONTENTS`、`R-TMGI-MCC-MNC-PRESENCE`、
     `R-DELEGATED-TMGI-MCC-MNC`，删除错误的 TMGI 长度冲突记录。0x70 Requested
     MBS container 因此不再 incomplete，仅 MBMS/PLMN 值域委托。
   - **Non-3GPP delay budget（P1-03）**：不再把单数可选 wrapper 字段
     `packet_filters` 声明为 REPEATED_ELEMENT；新增 EXECUTABLE 规则
     `R-PACKET-FILTER-LIST-LAYOUT` 表达 `PacketFilterList` wrapper（repeated
     `PacketFilter` + container-end），entry 布局的 conditional block 以 FIELD
     step 引用之；`R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT` 仍为
     INCOMPLETE/fail-closed（无 packet-filter count、无 per-entry length，多个
     entry 拼接时边界不可推导），冲突
     `C-NON-3GPP-DELAY-BUDGET-PF-LIST-BOUNDARY` 记录受影响规则 id 并保持
     `DO_NOT_ENFORCE_PENDING_REVIEW`。
   - **验证器（P1-02、P2-01/P2-02/P2-03）**：嵌套 layout step 在正确的 message
     context 中递归校验（字段存在性、repeated 语义、element message 类型、嵌套
     condition/layout/count/length/delegation 引用、readiness 约束）；
     `NasSpecConflict` 新增 `repeated string rule_ids` 并校验冲突语义；
     fixed bit region、per-message IEI 与 encoding-order 元数据均作为 hard
     failure 校验。

本轮仍不实现 NAS Decode/Encode，也不把 ProtoBuf 序列化称为 NAS Codec。

## 17. 第二轮独立复核整改（2026-12-14）

Phase A 第二轮独立复核结论为 CHANGES_REQUIRED，剩余问题集中在验证器约束完整性与少量
文档一致性；未要求重新设计 Phase A。本轮按最小必要范围整改，不扩大 ProtoBuf Schema
的业务覆盖，不实现 NAS Encoder/Decoder，不修改 PR #39 或任何已发布契约。

1. **多字节位域重叠验证（P2-01）。** 统一 `bit_octet` / `bit_msb` / `bit_width` 的
   坐标语义（见 §3 第 3 条），验证器用 `bit_positions()` 把字段与 fixed bit region
   都映射到实际占用的每一个 `(octet, bit)`；跨 octet 字段（20-bit Flow Label、
   12-bit VID、11-bit packet-filter count、16-bit length/value 等）不再被压缩到首个
   octet。fixed region 与多 octet 字段在第二/第三 octet 的重叠成为硬失败，字段
   坐标残缺（`bit_octet` 无 `bit_width`）或 `bit_msb` 越界也成为硬失败。合法
   Schema 的位编码定义未改变；`variable_position` 字段的坐标相对其 trailer 段，
   不与 message 级 fixed region 比较。
2. **IEI 与 IE Format/Category 一致性（P2-02）。** 依据 TS 24.007
   §11.2.1.1.3/§11.2.1.1.4：4-bit IEI 是 type 1 半 octet IEI，必须是 format `TV` 且
   category `TYPE_1`；其他类别不得声明 4-bit IEI，type 1 IE 也不得声明 8-bit IEI。
   alternate IEI（如 legacy 0x7F）同样受该约束。IEI 唯一性仍按 message 作用域，
   不引入全局唯一性。
3. **Conditional Block 与字段条件一致性（P2-03）。** 当 conditional block 的条件
   规则直接 binding 到该 block 内编码的字段时，字段自身的 `condition_rule_id`
   必须与 block 条件相同；若字段条件与 block 条件互相独立（block 规则不 binding
   该字段），则允许共存。描述符模型无法证明两个不同 rule id 语义等价，验证器
   不做这种推断，也不错误禁止合法的嵌套条件或多个独立条件。TMGI 与 Non-3GPP
   布局保持原状且继续通过验证。
4. **Oneof Encoding Order 一致性（P2-04）。** 非 synthetic oneof 的互斥成员必须
   全部声明 `encoding_order` 且共享同一编码位置（只有其中一个会被编码），该位置
   不得与普通字段或其他 oneof 冲突。`Ipv6ConnectionInformation` 与
   `Ipv4v6ConnectionInformation` 的 IPv6 address/prefix 成员此前因机械转换保留了
   不同的 order（4 vs 3、9 vs 8），本轮统一为同一位置（3、8）；由于二者本来就
   互斥，wire 编码顺序不变，仅元数据与 descriptor 字节变化。ProtoBuf oneof 的
   互斥语义未改变。
5. **TMGI 规范来源与文档一致性（P2-05）。** `evidence/toolchain.json` 增加
   TS 24.008 §10.5.6.13（TMGI，figure 10.5.154 / table 10.5.168）与 TS 23.003
   §30.2（5GS MBS TMGI structure；其 NOTE 指向 EPS 的 §15.2）的使用范围；
   24.007/24.008/23.003 官方归档在 2026-12-14 重新下载并记录 archive/inner-docx
   SHA-256（23.003 使用 Release 19 的 `23003-j80.zip`，V19.8.0；文件名相近的
   `23003-i80.zip` 实际是 Release 18 的 V18.8.0，未被用作 Rel-19 来源）。TS 24.501 V19.6.2 §9.11.4.30 的
   official docx 中确认 TMGI 按 TS 24.008 §10.5.6.13 "从 octet 2 开始"编码、
   结构由 TS 23.003 定义；TS 24.008 V19.5.0 official docx 中确认
   clause/figure/table 编号；TS 23.003 V19.8.0 clause 30.2 确认 MBS Service ID
   为 3 octets、MCC/MNC 位数。官方规范、内部 DOCX 快照与 Schema 编写时间继续
   分开记录；未取得或未验证的来源（如 ITU-T E.212 Annex A）明确标注、不编造
   哈希。本地规范对拍结果与 CI Skip 记录继续分开。
6. **未来 NAS Codec Engine 架构表述统一（仅文档）。** 以 `ca-client-tools`
   Issue #60 / PR #61 为准：首选 DescriptorSet 驱动的 Runtime Interpreter；静态
   代码生成仅作为未来可选优化；ProtoBuf + Custom Options + FileDescriptorSet
   是唯一权威 Schema；不增加 YAML Schema 或第二套 Protocol IR；Free5GC 仅为可选
   差分测试证据，不是未来 Engine 的运行时依赖。本轮不实施 Codec Engine，也不改变
   Provider 3.0.0。

本轮不重新打开已解决结论：`R-MBS-TMGI-SESSION-ID-LAYOUT` 仍为 EXECUTABLE，
`R-DELEGATED-TMGI` / `R-DELEGATED-TMGI-MCC-MNC` 仍为 DELEGATED（contents 长度 3 或
6 octets）；`R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT` 仍为 INCOMPLETE/fail-closed；
`R-DELEGATED-UNKNOWN-PACKET-FILTER-COMPONENT` 保持 fail-closed 语义。本地与 CI
验证结果、DescriptorSet SHA-256 变化原因与测试计数见
[`phase-a-rule-readiness.md`](phase-a-rule-readiness.md) 与 `evidence/commands.md`。
