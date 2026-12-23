# Phase 2-F.3｜NAS 条件字段 Presence 关系语义

2026-12-23 · 基线 `main` `2381d5298a5f009b8ceab8ed9e741a894aa7005b`。
本报告覆盖 ca-schemas 侧的规则模型、版本与规则迁移；nas-codec 的引擎实现、
真值表和真实语料 A/B/C/D/E 回放见 nas-codec 的 Phase 2-F.3 报告。

## 1. 结论

- 条件绑定新增显式 `presence_relation`，取值为
  `NECESSARY_ONLY`、`SUFFICIENT_ONLY`、`BICONDITIONAL`、`ADVISORY`。
- 全量复核 380 条条件规则、489 个绑定：76 条迁移为 `NECESSARY_ONLY`，
  1 条为建议性 ADVISORY，206 条迁移为 `SUFFICIENT_ONLY`，97 条保持/确认 `BICONDITIONAL`。
  其中 92 条 `BICONDITIONAL` 是 IE 内部或布局结构条件，保持原语义。
- 36 条摘要含 “May be included only when” 的候选规则全部迁移为
  `NECESSARY_ONLY`。另外 40 条明确使用 permission/only-if 语义的规则也迁移为
  `NECESSARY_ONLY`。
- Schema `2.3.0` → `2.4.0`；Registry `5` → `7`；规则数量仍为 833。
- 新 Descriptor：`evidence/nas_schema.descriptor.pb`
  - SHA-256：`a491e4043069496f92829e358a674cd48d487e8b3cf05cec8a3729b58cffed08`
  - 字节数：`1242693`
  - 生成器：pinned protoc 37.0。
- 公开契约新增枚举和绑定字段，vendored contract 固定到 nas-codec commit
  `9869084db7e6a5c0cc92c3001d07e5770ba5c2c3`。

## 2. 为什么是 Registry 7 而不是 6

仓库已经记录并保留了一个声明 registry generation `6` 的 NewNAS 源夹具：
`examples/newnas/schema/nas_newnas_rules.proto`（496 条源规则中的 8 条子集，
见 nas-codec `docs/round1-1-registry-v5-only.md`、`docs/full-schema-round1-2-report.md`）。
该夹具不是 CA 全量 registry，但它真实占用 generation 6，并被引擎作为
`UNSUPPORTED_REGISTRY_VERSION` 的负例保留。若本轮 CA 正式 registry 也使用 6，
同一命名空间会同时表示两个不同的规则词汇表，引擎无法只用版本号区分。

因此按仓库版本治理选择 **Registry 7**。旧引擎只接受 5，新引擎只接受 7；
generation 6 继续由 NewNAS 源夹具占用并保持拒绝。没有长期双版本兼容分支。

## 3. 规则模型

`contracts/nascodec/v1/nas_options.proto` 新增：

```proto
enum NasConditionPresenceRelation {
  NAS_CONDITION_PRESENCE_RELATION_ADVISORY = 4; // no mandatory predicate
  NAS_CONDITION_PRESENCE_RELATION_UNSPECIFIED = 0;
  NAS_CONDITION_PRESENCE_RELATION_NECESSARY_ONLY = 1;  // P -> C
  NAS_CONDITION_PRESENCE_RELATION_SUFFICIENT_ONLY = 2; // C -> P
  NAS_CONDITION_PRESENCE_RELATION_BICONDITIONAL = 3;   // P <-> C
}

message NasConditionBinding {
  // existing fields 1..4
  NasConditionPresenceRelation presence_relation = 5;
}
```

真值表（C = 条件成立，P = 字段存在）：

| C | P | NECESSARY_ONLY | SUFFICIENT_ONLY | BICONDITIONAL |
|---|---|---|---|---|
| false | false | PASS | PASS | PASS |
| false | true | VIOLATION | PASS | VIOLATION |
| true | false | PASS | MISSING | MISSING |
| true | true | PASS | PASS | PASS |

约束：

- Registry 7 的每个条件绑定必须显式声明关系；`UNSPECIFIED` 和未知值在
  Schema validator 与 nas-codec Loader 都被拒绝。
- 关系放在 binding 层，绑定同时保留 `scope`；允许同一规则在不同字段、
  Decode/Encode 方向分别声明关系。同一目标字段的绑定 scope 不能重叠。
- 关系只作用于字段存在性校验。Conditional Block 的布局执行仍按条件表达式
  求值，不套用 presence 关系；oneof 选择、length/count、value layout 等
  结构条件也不套用该关系。
- 规则摘要、注释、字段名和表格 presence 不参与运行时语义判定。

## 4. 全量复核方法与证据

证据来源：

- 3GPP TS 24.501 V19.6.2 官方 DOCX，SHA-256
  `b21fa8f20e939067a338f85c9375179d5f6cd1c9368c395232c5e8bcae819eaa`；
- 3GPP TS 24.008 V19.5.0（TMGI 结构规则）本地 DOCX；
- 当前正式 `evidence/nas_schema.descriptor.pb` 的 380 条
  `NAS_RULE_KIND_CONDITIONAL` 规则和 489 个绑定。

复核方法是逐条读取规则 `spec_ref` 指向的协议条款、字段定义表和发送/接收
义务措辞，而不是只匹配 summary 关键词。扫描清单在
`evidence/phase2f3-rule-review.csv`，包含每条规则的 Rule ID、Message、Field、
spec_ref、原文关键句、当前/建议关系、Decode/Encode scope、context key、
样本首错影响和判定理由。

判定规则：

- 协议使用 “may include”“may be included”“only if”“only when” 等
  permission/restriction 措辞：条件只是允许出现的必要条件，迁移为
  `NECESSARY_ONLY`。
- 协议使用 “shall include”“shall be included”“should include” 或
  被动包含义务句式，且没有 only-if/if-and-only-if 限制：条件成立要求存在，
  迁移为 `SUFFICIENT_ONLY`；该条规则不单独反向禁止条件不成立时的存在。
- 协议明确 “if and only if”、逐位/长度决定的存在，或规则只约束 IE 内部
  结构（字段选择、块布局、length/count、表格备注规定的精确形态）：保持
  `BICONDITIONAL`。
- 条款原文不可获取的规则保留现有执行语义；本轮没有 `NEEDS_REVIEW` 或
  `SOURCE_UNAVAILABLE` 规则。

## 5. 判定结果

全量 380 条条件规则：

| 建议关系 | 规则数 | 说明 |
|---|---:|---|
| `NECESSARY_ONLY` | 76 | 36 条原文候选 + 40 条明确 permission/only-if 规则 |
| `SUFFICIENT_ONLY` | 206 | 明确包含义务，未声明反向禁止 |
| `BICONDITIONAL` | 97 | 92 条结构/布局条件 + 5 条顶层规则保持双向 |
| ADVISORY | 1 | 仅建议，不因缺失或出现拒绝报文 |
| 合计 | 380 | |

判定状态：`CONFIRMED` 228 条，`UNCHANGED` 92 条
（结构条件），`NEEDS_REVIEW` 60 条，`SOURCE_UNAVAILABLE` 0 条。

5 条确认保持顶层 `BICONDITIONAL` 的规则：

- `R-AUTHFAIL-AUTHENTICATION-FAILURE-PARAMETER`：原文 if and only if；
- `R-REGACC-NON-3GPP-NW-POLICIES`：non-3GPP 禁止 + network needs 时包含，
  两条子句共同构成双向语义；
- `R-ULNASTRANSPORT-PDU-SESSION-ID`、`R-DLNASTRANSPORT-PDU-SESSION-ID`、
  `R-CPSERVICEREQ-PDU-SESSION-ID`：字段表 presence requirement 为 C。

## 6. 与 29/24 条 MISSING_MANDATORY 的对应关系

Phase 2-E/2-F.2 的 848 行历史上下文中，旧 Descriptor 的 29 条
`MISSING_MANDATORY` 全部来自以下 4 条规则（原始/去重：408/299）：

| Rule ID | 旧首错数（408/299） | 协议依据 | 新关系 |
|---|---:|---|---|
| `R-DLNASTRANSPORT-BACK-OFF-TIMER-VALUE` | 22 / 19 | TS 24.501 8.2.11.5 “The AMF may include this IE to indicate the back-off timer value when …” | `NECESSARY_ONLY` |
| `R-ULNASTRANSPORT-NON-3GPP-ACCESS-PATH-SWITCHING-INDICATION` | 4 / 3 | TS 24.501 8.2.10.10 “The UE may include this IE when …” | `NECESSARY_ONLY` |
| `R-PDUSESSMODREJ-RE-ATTEMPT-INDICATOR` | 2 / 1 | TS 24.501 8.3.8.4 “The network may include this IE if …” | `NECESSARY_ONLY` |
| `R-PDUSESSESTREJ-BACK-OFF-TIMER-VALUE` | 1 / 1 | TS 24.501 8.3.3.2 “The network may include this IE if …” | `NECESSARY_ONLY` |

这些字段缺席时条件约束已满足，不再要求 Context；字段存在且条件不满足时
仍然拒绝。原 29 条中没有一条要求条件成立时字段必须存在。

## 7. 测试与门禁

本地已验证：

- `python scripts/generate_nas_proto.py --protoc <protoc 37.0> --check`；
- `python scripts/validate_nas_rules.py --check-coverage`；
- `python scripts/nas_coverage_report.py --check`；
- `python -m unittest tests.test_nas_proto_schema tests.test_nas_rule_readiness`
  通过（182 tests，2 个 external-DOCX skip）。

新增测试覆盖：全部绑定显式关系、76/206/97/1 分布、Phase 2-F.3 关键规则关系、
`UNSPECIFIED` 和未知关系被 validator 拒绝。真实样本回放和 A/B/C/D/E
版本隔离结果见 nas-codec 报告。

## 8. 未修改范围

- 不改变 NAS message / field 编号、基础类型、位坐标或 Wire 布局；
- 不改变条件表达式的布尔求值含义；
- 不改 delegated packet filter、placement、length/count、oneof、
  conditional block 或 REPEATED_REQUIRED 的结构语义；
- 不修改 Phase 2-F.2 的显式 presence 迁移或生成代码；
- 不引入多 Registry 兼容分支，不合并、不打 Tag、不发布。

## 独立复核补充（2026-12-23）

本节限定前文的确认范围。上面的迁移数量描述当前实现，不代表全部规则已通过独立协议验收。

- 已核对 [24.501 V19.6.2](https://www.3gpp.org/ftp/Specs/archive/24_series/24.501/24501-j62.zip) 的 DOCX 摘要与上述 SHA-256 一致。对 288 条顶层规则按条款邻近文本检索，另核对 [24.008 V19.5.0](https://www.3gpp.org/ftp/Specs/archive/24_series/24.008/24008-j50.zip) 的 TMGI 连续八位组约束。未逐项认证所有结构表达式。
- 8.2.6.35 有两个同号标题。Service-level-AA container 的证据已按标题修正，条件仍是 UAS 服务注册，Paging restriction 单独保留。
- 8.2.7.59 使用 should。已改为 ADVISORY，四种组合均通过本绑定，不请求额外上下文，保留独立检查。
- 76 条 P ⇒ C 候选中，60 条的证据摘录不含 only。仅有 may if 不足以推导条件为假时必须禁止字段出现。该文本筛选仅用于排序，不能据此批量放宽或判错。优先核验 DL NAS Transport 的 Back-off timer value 和 UL NAS Transport 的 Non-3GPP access path switching indication，分别涉及原 22 和 4 条缺字段首错。消除错误的必选约束和证明反向禁止是两个独立问题。
- 60 条逐项标记 NEEDS_REVIEW，保留原有出现限制，未新增反向禁止。合并前应确认上述强制约束的独立依据或收窄执行范围。
