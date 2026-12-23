# Phase 2-F.2｜NAS Schema 显式 Presence 迁移

2026-12-23 · 基线 `main` `707d8132b5e28478589402410ceaae26f230e263`。
本报告只覆盖 ca-schemas 侧的 Schema 变更；nas-codec 回放与 A/B/C 对照见
nas-codec 的 Phase 2-F.2 报告。

## 1. 扫描范围与结论

扫描对象是固定的正式 `evidence/nas_schema.descriptor.pb`（迁移前 SHA-256
`0dc3c79c374586669543ac5ac7fe9ac1c0f7bcf9509ee34b58fda8a71df9add6`），
覆盖 58 个 NAS 消息与 177 个 IE 的全部 1930 个字段：

- 读取每个字段的 `(nascodec.v1.nas)` 选项、ProtoBuf 字段号、基础类型、
  `has_presence`、`oneof` 归属、`bit_octet`/`bit_msb`/`bit_width` 与
  `condition_rule_id`。
- 只把“presence 依赖”纳入候选：字段本身声明 `NAS_IE_PRESENCE_CONDITIONAL`
  或被条件表达式作为 presence 操作数读取。layout、count、length 规则只要求
  读取标量值，不依赖 ProtoBuf presence，因此不构成零值缺失问题。
- 迁移前共有 23 个隐式 presence 的条件标量/枚举/布尔/位域字段。其中 13 个
  已经位于真实 oneof（proto3 oneof 自带 presence），不属于缺陷。
- 其余 10 个全部位于 `FiveGsMobileIdentity`，共享条件规则
  `R-5GMM-MOBILE-IDENTITY-OCTET1-BITS`。另有 39 个 `field-presence`
  条件操作数目标被逐一检查：除上述字段外，目标均为 message/bytes 已带显式
  presence 的字段，或已经是 proto3 `optional` 的字段。

因此本轮确认需要处理的是 `FiveGsMobileIdentity` 的 10 个类型相关字段。
其中 9 个字段的合法 wire 值包含零/false/枚举 0，必须改为显式 presence；
`guti_or_stmsi_fixed_bits` 的合法值固定为 30，永远不会与 ProtoBuf 默认零
冲突，保留隐式 presence，不做机械迁移。

## 2. 候选清单

`HasPresence` 列是迁移前值。Wire 布局均为 value octet 1 内的 TS 24.007
位坐标。条件规则均为 `R-5GMM-MOBILE-IDENTITY-OCTET1-BITS`，即该字段在
对应 `type_of_identity` 下必须存在。

| Message | Field | Field Number | Proto 类型 | 当前 HasPresence | 关联 Rule ID | Wire 布局 | 是否需要显式 presence | 修改依据 |
| --- | --- | ---: | --- | --- | --- | --- | --- | --- |
| `FiveGsMobileIdentity` | `guti_or_stmsi_fixed_bits` | 2 | `uint32` | false | `R-5GMM-MOBILE-IDENTITY-OCTET1-BITS` | bit 8..4, width 5 | 否 | 合法值固定为 30（`value_min=value_max=30`），非零，默认值不会与合法值冲突 |
| `FiveGsMobileIdentity` | `identity_digit_1` | 3 | `uint32` | false | `R-5GMM-MOBILE-IDENTITY-OCTET1-BITS` | bit 8..5, width 4 | 是 | BCD 身份数字 1 的合法范围含 0 |
| `FiveGsMobileIdentity` | `odd_even_indication` | 4 | `bool` | false | `R-5GMM-MOBILE-IDENTITY-OCTET1-BITS` | bit 4, width 1 | 是 | 偶数位数为合法 false |
| `FiveGsMobileIdentity` | `supi_format` | 5 | `SupiFormat` enum | false | `R-5GMM-MOBILE-IDENTITY-OCTET1-BITS` | bit 7..5, width 3 | 是 | 枚举 `SUPI_FORMAT_IMSI = 0` 为合法值 |
| `FiveGsMobileIdentity` | `suci_spare_bit8` | 6 | `uint32` | false | `R-5GMM-MOBILE-IDENTITY-OCTET1-BITS` | bit 8, width 1 | 是 | 规范值固定为 0（`value_min=value_max=0`） |
| `FiveGsMobileIdentity` | `suci_spare_bit4` | 7 | `uint32` | false | `R-5GMM-MOBILE-IDENTITY-OCTET1-BITS` | bit 4, width 1 | 是 | 规范值固定为 0（`value_min=value_max=0`） |
| `FiveGsMobileIdentity` | `mauri` | 8 | `bool` | false | `R-5GMM-MOBILE-IDENTITY-OCTET1-BITS` | bit 4, width 1 | 是 | false 是合法指示值 |
| `FiveGsMobileIdentity` | `mac_spare_bits` | 9 | `uint32` | false | `R-5GMM-MOBILE-IDENTITY-OCTET1-BITS` | bit 8..5, width 4 | 是 | 规范值固定为 0（`value_min=value_max=0`） |
| `FiveGsMobileIdentity` | `no_identity_spare_bits` | 10 | `uint32` | false | `R-5GMM-MOBILE-IDENTITY-OCTET1-BITS` | bit 8..4, width 5 | 是 | 规范值固定为 0（`value_min=value_max=0`） |
| `FiveGsMobileIdentity` | `eui64_spare_bits` | 11 | `uint32` | false | `R-5GMM-MOBILE-IDENTITY-OCTET1-BITS` | bit 8..4, width 5 | 是 | 规范值固定为 0（`value_min=value_max=0`） |

## 3. 实际修改

同时给空的 `NoIdentity` 变体补上明确的
`(nascodec.v1.nas_wire) { value_octets: 0 }` 元数据：该变体在 value octet 1
之后没有内容。否则 Codec 在没有长度元数据时会为该空消息推导 1 个 octet，
导致 no-identity 类型（其 `no_identity_spare_bits` 合法值就是 0）在修复
presence 后仍以 `TRAILING_OCTETS` 失败。该元数据与既有
`EpcoSupportIndicator`/`MatchAllComponent` 的零长度声明同类，不改变任何
字段或 NAS wire 布局。


9 个字段在 ProtoBuf 源中增加 proto3 `optional`：

- `identity_digit_1`
- `odd_even_indication`
- `supi_format`
- `suci_spare_bit8`
- `suci_spare_bit4`
- `mauri`
- `mac_spare_bits`
- `no_identity_spare_bits`
- `eui64_spare_bits`

未改变字段编号、字段名称、基础类型、枚举值、条件规则 ID、位坐标、
NAS wire 布局或位宽。未修改生成器逻辑。`guti_or_stmsi_fixed_bits` 保持
隐式 presence。没有把全部标量机械改为 `optional`。

## 4. 版本与 Descriptor

- Schema 版本：`2.2.0` → `2.3.0`（字段 presence 语义变更，字段 ABI 与
  wire 布局不变；8 个 schema 文件与消息级版本同步更新）。
- Rule registry 版本：保持 `5`。Registry 格式、规则数量（833）和规则语义
  均未变化，不升级 Registry 版本。
- 新 Descriptor：`packages/ca/protocol/nas/v1/evidence/nas_schema.descriptor.pb`
  - SHA-256：`520273add0f33b7f72fa9397eb0d24687445ec4a3711878462935c1e8d29a5f6`
  - 字节数：`1241315`
  - 生成方式：`python scripts/generate_nas_proto.py --protoc <protoc 37.0>`
- 同步重新生成：`generated/python/*_pb2.py`、`conditional-rules.json`、
  `evidence/nas_schema.descriptor.identity.json`；
  重新投影 `evidence/rule-coverage-0xc9.json` 与
  `evidence/coverage-full.json`；`ie-inventory.json` 与
  `evidence/conformance.json` 的 `schema_version` 更新为 `2.3.0`。
- `scripts/validate_nas_rules.py` 的受支持 schema 版本集合更新为 `{"2.3.0"}`。
- 旧的 `2.2.0` Descriptor 未提交到 nas-codec，仍作为外部基线用于 A/B/C
  对照；本仓库历史上记录 `2.2.0` 的 round-2/probe 报告保留为历史证据。

## 5. 兼容性影响

- **生成代码 API**：9 个字段在 Python 生成类中新增 `HasField("…")`、
  `ClearField("…")` 等 presence API；字段类型和默认值访问方式不变。
  生成 `.pyi` 无字段类型变化。Go/其他语言消费的是 Descriptor。
- **ProtoBuf 序列化**：字段显式设置为 0/false/枚举 0 时会出现在序列化
  结果中；未设置时仍不出现。这是本次迁移的目的，旧消息中已经丢失的
  presence 无法从旧字节恢复。
- **Descriptor 兼容性**：字段编号、类型、选项和文件结构不变；新增
  `proto3_optional` 与对应的合成 oneof（名称以下划线开头）。真实业务
  oneof `identity` 不受影响。Codec 与校验器必须过滤合成 oneof；本仓库
  validator 与测试按 `_` 前缀区分，nas-codec 的读取路径同样过滤 synthetic
  oneof。
- **Registry**：无变化。条件规则的必要性/充分性语义未修改。

## 6. 验证

- `python scripts/generate_nas_proto.py --protoc <protoc 37.0> --check`
  通过（生成物、Descriptor、identity、规则投影无漂移）。
- `python scripts/validate_nas_rules.py --check-coverage` 通过。
- `python scripts/nas_coverage_report.py --check` 通过。
- `python -m unittest tests.test_nas_proto_schema tests.test_nas_rule_readiness`
  通过（175 tests，2 个 external-DOCX skip）。
- 新增 `MobileIdentityExplicitPresenceTests`，覆盖：零/ false / 枚举 0 与
  缺省在 ProtoBuf Marshal/Unmarshal 后保持、合成 oneof 不进入业务 oneof、
  `identity` oneof 选择不受影响、非零固定值字段没有机械改为 optional。
- Round-2 的 full-schema DOCX 对比（PASS=10017 等）是 `2.2.0` 的历史
  结果，本轮未重新执行，不作为 `2.3.0` 的验证结论。
