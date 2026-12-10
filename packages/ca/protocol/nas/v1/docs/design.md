# ProtoBuf as authoritative CA NAS schema — design and evaluation

本文件记录本轮技术验证的设计、ProtoBuf 表达力评估、限制与后续工作量。样例消息为
3GPP TS 24.501 V19.6.2 PDU SESSION MODIFICATION REQUEST（Table 8.3.7.1.1，共 21 个 IE）。

## 1. 目标与硬约束

- ProtoBuf 是 CA NAS 协议结构的**唯一权威定义源**；不引入独立 CA Protocol IR，不维护
  第二套 NAS IE 元数据模型。
- 3GPP TS 24.501 是唯一 NAS 语义依据；TS 24.007 用于核对 IE 基本编码格式。
  Free5GC v1.3.1 只作为实现参考，不能反过来定义协议结构。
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
   `bit_msb` 是字段最高位在所在 octet 的 1-based bit 号（1=LSB）。
4. **列表元素框架用 layout rule。** 不同列表的元素前缀不同：QoS rule 是
   `QRI(1)+length(2)+...`，packet filter 是 `direction/id(1)+length(1)+...`，
   PCO unit 是 `protocol id(2)+length(1)+...`，Service-level-AA parameter 是
   `type(1)+length(1/2)+...`。不能用单一 `element_length_octets` 表达，因此用
   `element_layout_rule_id` 指向 `conditional-rules.json` 的稳定规则。
5. **oneof 用于互斥结构。** PacketFilterComponent 的 25 种 type、QoS rule 的
   packet filter list 三态、AdditionalParameter 的容器类型、Service-level-AA
   parameter 类型、MBS session ID 类型、Non-3GPP device connection information
   都用 oneof。discriminator（线上 type octet / parameter id / container id）
   记录在 option 中，而不是从 oneof 字段名反推。
6. **未知内容可保留。** proto3 unknown fields 在 parse/serialize 中保留；此外
   消息提供 `unknown_information_elements`（IEI、format、length、value、
   wire_position）保留未来/未识别 IE。Packet filter component、PCO 容器、QoS flow
   parameter、EPS parameter、Service-level-AA parameter 也有 Unknown variant。
7. **不把"条件"写成业务逻辑。** 例如 QoS rule 的 precedence/QFI 是否出现取决于
   operation code（create/delete/modify 的多种子操作），schema 只声明
   `condition_rule_id`/`condition_spec_ref`；是否合法由未来 generator/validator 按
   TS 24.501 Table 9.11.4.13.1 实现。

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
| MBS container | 完整容器 + session ID oneof | MBS operation/type 为 bit field；TMGI 结构按规范委托给 TS 24.008/23.003；IPv4/IPv6 source-specific multicast 地址完整建模 |
| Service-level-AA container | 完整容器 + 7 个嵌入 IE message | type 字段即嵌入 IE 的 IEI；length 宽度按嵌入 IE 的 type 决定（rule）；7 种嵌入 IE 的结构分别建模 |
| Non-3GPP delay budget | 完整容器 + entry | 2-octet 数值、PFPI/QFIPI、QFI list、packet filter list（复用 §9.11.4.13 结构） |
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

建议的生成器输入：`FileDescriptorSet`（本包 `evidence/nas_schema.descriptor.pb`）+
`conditional-rules.json`。生成器需要：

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
9. **测试可信度**：新增由规范文本/图表独立编码的 fixture
   `evidence/spec-table-8.3.7.1.1.txt` 与 `evidence/spec-bit-expectations.json`，
   测试直接把 descriptor 与 fixture 对拍；同时新增 reserved 字段号复用失败、
   generated-code/descriptor 字节级漂移、`.gitattributes` 二进制保护等测试。
   测试总数由 42 增至 52。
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
