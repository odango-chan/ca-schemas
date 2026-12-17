# Phase 2-B 最终工程收尾报告（2026-12-17）

范围：nas-codec PR #6、ca-schemas PR #44 的 Loader / Registry v5 收尾。
本轮没有实施 Phase 2-C/D/E、完整 Wire Decode/Encode、Rule Interpreter、Security Runtime、Ciphering/MAC/SQN 或 Inner Plain NAS Dispatch，也没有启动下一阶段。

## 0. 基线、当前身份与结论

- nas-codec：分支 `feat/phase2b-loader-registry-20261216`，PR #6，base `main`。
- ca-schemas：分支 `feat/nas-phase2b-descriptor-20261216`，PR #44，base 仍是 `feat/nas-qos-flow-bitrate-presence-20261214`（没有改动与 PR #39～#42 的关系）。
- 当前 Descriptor：Schema Version `2.2.0`、Registry `5`、NAS Messages `58`、Rules `833`。
- 本轮发现并修正了 `PduSessionModificationRequest` 的消息级 `schema_version` 仍为 `2.1.0` 的遗留不一致；生成的 Descriptor 因此从基线
  `b04b04b47ac4d574c8d116785ce32520f4c3904841f53a6343b6dddb943a2007`
  变为
  `0dc3c79c374586669543ac5ac7fe9ac1c0f7bcf9509ee34b58fda8a71df9add6`
  （字节数仍为 `1,241,029`，文件级 Schema Version 仍为 `2.2.0`，没有新增或修改任何 wire field、message、enum、rule 或 registry 版本）。
- 本次收尾的结论是 **Loader / Registry v5 验收 PASS（本地）**，CI 的普通 Go 门禁与 ca-schemas schema/registry 门禁 PASS；完整 Descriptor 的 Loader 集成验证由受控本地 probe 执行，**不是 CI 结果**。完整 Codec、规则解释执行和 Security Runtime 仍为 **NOT_RUN**。

## A. 整改报告

### A.1 发现清单

| 编号 | 严重程度 | 文件 / 位置 | 原因 | 整改措施 | 验证结果 |
|---|---|---|---|---|---|
| F-01 | High | nas-codec `framing_test.go:25,581,584`；`phase2b_test.go:39-42` | 当前正式 Descriptor 已经改变，但两个完整 Descriptor 测试仍断言旧 SHA（`6d965...`）、旧 header/mandatory 计数（234/70）和旧 role 计数（196/62）。CI 不 provision 外部 Descriptor，测试被跳过，所以本地与 CI 都没有暴露。 | 更新为最终 SHA `0dc3...`、header/mandatory 233/71、role 195/63；保留完整 Descriptor 的 58 messages 和 Registry v5 断言。 | 使用完整 Descriptor 运行 `go test` 与 `go test -race` PASS；`TestFullDescriptorLoadFromEnvironment` 和 `TestPhase2BFullDescriptorLoad` 均 PASS。 |
| F-02 | High | ca-schemas `packages/ca/protocol/nas/v1/nas_5gsm.proto:53`；nas-codec `schema.go:570-573`；ca-schemas `scripts/validate_nas_rules.py:1742`；`tests/test_nas_proto_schema.py:1527` | 正式 Descriptor 中 `PduSessionModificationRequest` 的消息级 `schema_version` 为 `2.1.0`，而 8 个 schema 文件及身份记录为 `2.2.0`。Loader 只检查文件级版本，ca-schemas 的 validator 也没有全局检查消息级版本。 | 将该消息的 `schema_version` 改为 `2.2.0`；Loader 新增消息级版本一致性检查；ca-schemas validator 新增全局检查，并新增测试。重新生成 Descriptor、Python 绑定、Descriptor identity 和 0xC9 coverage。 | `generate_nas_proto.py --check`、规则 validator、全量 295 个 unittest（9 skipped）PASS；最终 Descriptor SHA 为 `0dc3...`，58/833/5/2.2.0 一致。 |
| F-03 | High | nas-codec `.github/workflows/go.yml`；ca-schemas `.github/workflows/validate.yml` | Workflow 在 CI 中执行 `gofmt -w`、重新生成并 `git commit` / `git push`，并申请 `contents: write`；这会把校验流程变成源码写入与自动提交流程，也会掩盖生成物漂移。 | 删除所有 commit/push/write 步骤；两仓校验 workflow 顶层改为 `contents: read`。fixture 校验改为生成到 `$RUNNER_TEMP` 后与已提交文件做 `cmp`；ca-schemas 只执行 `--check` 和 `--check-coverage`。nas-codec 增加“tracked files not modified”检查。 | GitHub Actions 最终 PR 事件运行成功（见 C 节）；工作区校验步骤只读。 |
| F-04 | Medium | ca-schemas `.github/workflows/validate.yml` 触发条件 | `pull_request` 只覆盖 `main`，而 PR #44 的 base 是 feature branch；同时 feature branch 的 push 与 PR 会重复触发校验。 | `pull_request` 不再限制 base branch；`push` 只保留 `main`；保留 `workflow_dispatch`。PR #44 现在有独立 pull_request 校验结果。 | PR #44 的最终检查为 pull_request 事件；旧的重复 push/pull_request 运行不被当作新结果。 |
| F-05 | Medium | ca-schemas `.gitattributes:5`；`contracts/nascodec/v1/nas_options.proto` | 在 Windows 工作区，contracts 文件被 checkout 成 CRLF，导致 vendored contract 的工作区 SHA 与 toolchain 记录不符；虽然 Git blob 与 nas-codec 一致，但 `generate_nas_proto.py --check` 在本地失败。 | 增加 `contracts/** text eol=lf`，将工作区恢复为 LF。Git blob 仍为同一内容；nas-codec 与 ca-schemas 的 contract 规范 LF SHA 均为 `73ad60ab...`。 | `generate_nas_proto.py --check` 重新 PASS；contract 字节一致性可复现。 |
| F-06 | Medium | nas-codec `message.go` 的 `buildMessageType` 与新增 `validateOptionalIEFormat` / `validateAlternateIEIs`（约 80-360 行） | `OPTIONAL_IE` 只检查了“有 IEI 且 format 非空”，没有拒绝 V/LV/LV-E 这类不能携带 IEI 的格式；4-bit IEI 也没有限制为 TV；IEI 值未检查是否溢出声明宽度；alternate IEI 的宽度和值未检查。 | 增加可选 IE 的格式集合检查（T/TV/TLV/TLV-E）、4-bit IEI 必须 TV 的检查、IEI 值宽度检查、alternate IEI 宽度/值/重复检查；对 header/spare/mandatory V 明确禁止长度指示器。 | 新增 `TestLoaderMetadataConsistency` 覆盖格式、宽度、alternate IEI、长度指示器等，PASS；完整 Descriptor 仍可加载。 |
| F-07 | Medium | nas-codec `message.go:76` | 合约规定 `encoding_order` 是 1-based，Loader 接受了 0。 | 在 Loader 中拒绝 `encoding_order == 0`。 | 新增测试 PASS；完整 Descriptor 无 0 值。 |
| F-08 | Medium | nas-codec `schema.go:477`、`metadata.go:1889` 的 readiness 校验 | Rule readiness 的 closed set 是 1..4；Loader 之前接受未知 readiness，可能把未分类规则当作可执行元数据。 | Load 时拒绝非 1..4 的 readiness。 | 新增 `TestLoaderMetadataConsistency` 子测试 PASS；完整 833 条规则全部通过。 |
| F-09 | Medium | nas-codec `layout_validation.go:293-302` | `fixed_bit_regions` 没有检查合约要求的单 octet 语义（`bit_width <= bit_msb`），也没有在 Load 时检查固定值是否超出 `bit_width`。 | 在 Load 时拒绝跨 octet 的 fixed region 和越界 value；编码期原有检查保留。 | 新增测试覆盖跨 octet 与 value 溢出，PASS；完整 Descriptor 无违规。 |
| F-10 | Medium | nas-codec `rule_validation.go:25-74` | 只对消息可达的 element-layout 做了循环检查；未被任何消息引用的规则间循环仍可通过 Load，和“未知/非法规则结构必须在 Load 失败”不一致。 | 增加 registry-wide layout-cycle 检查，覆盖未引用规则和嵌套步骤；规则复用仍允许。 | 新增 detached cycle 测试 PASS；原有循环与规则复用测试 PASS。 |
| F-11 | Low | nas-codec `fuzz_test.go` | Fuzz 只以 `example.descriptor.pb` 为种子，没有覆盖 framing/envelope 和 container/rule 形状。 | 增加 framing、container fixture 种子；NewNAS descriptor 存在时作为额外可选种子，不污染 git。 | 10 秒 fuzz PASS，220,414 executions，123 个 baseline inputs，0 crash。 |
| F-12 | Medium | ca-schemas `codec-probe/engine-pin.json`、`codec-probe/README.md`、`evidence/codec-probe.json`、`evidence/toolchain.json` | 旧 pin 为 `e406...`，完整 Descriptor 证据使用旧 `b04b...` 和一次已移除的 one-off workflow；不能作为最终代码和最终 Descriptor 的可复现证据。 | 将 pin 更新为 nas-codec 最终 Head `aa2a18b...`；使用该 commit 在受控 Go 环境中构建 probe，执行 `Load(descriptor, LoadOptions{})`，记录 provenance、58 messages、Registry v5、Descriptor SHA `0dc3...`。明确标注为 local controlled build，不冒充 CI。 | probe 测试 PASS；probe 输出 `loaded=true`、`schema_version=2.2.0`、`registry_version=5`、`messages=58`、pin/build/runtime 全相等。 |
| F-13 | Low | nas-codec `docs/phase2b-loader-registry-v5.md`、`docs/registry-compatibility.md`、`docs/rule-coverage-matrix.md`；ca-schemas `codec-probe/README.md` 等 | 旧文档仍把 `b04b...`/`e406...` 当作当前身份，或仍把 one-off workflow 当作当前证据。 | 更新最终身份、最终计数和“local vs CI”说明；旧轮次文档中明确标注为历史证据的 Hash 保留。 | 当前文档与最终 Descriptor/engine pin 一致；旧证据仍在历史章节。 |

### A.2 明确没有改动的内容

- `nascodec.v1` contract 的字段语义、extension 编号和 option 名称没有改动；两仓契约的 Git blob 一致，规范 LF SHA 为 `73ad60ab6a710ee2a6e60ef26f2944ad56f76d3a26132fe3c406ae3ca2c9c0a8`。
- 833 条规则、Registry v5、58 个 NAS message、Schema Version 2.2.0 未变。
- 没有新增或修改 NAS wire field、message、enum、field number 或 rule payload。
- 没有修改 PR #39～#42，也没有改 PR #44 的 base 关系。

## B. 工程交付

| 仓库 | 分支 | Base SHA | 整改前 Head | 整改后功能/代码 Head | 整改 Commit | Diff Stat | PR |
|---|---|---|---|---|---|---|---|
| odango-chan/nas-codec | `feat/phase2b-loader-registry-20261216` | `f2d247c319cdd24c62bb9ce2f1f082a686b361fd` (`main`) | `051f3966490aebd67a355698bd71bde5ab97b74b` | `aa2a18b1cee7e7da2b90e20e4bb4380ed94aa7b0` | `3b087cbef8a3b7a7b8c74d35ad21af38f40967f5`（代码/CI/测试）、`aa2a18b...`（证据文档） | `git diff --stat 051f396..aa2a18b`：16 files, 356 insertions, 67 deletions | https://github.com/odango-chan/nas-codec/pull/6 |
| odango-chan/ca-schemas | `feat/nas-phase2b-descriptor-20261216` | `c6ddb7faee607df9fa16e43f9775f3167ef3e0d1`（PR #41 feature branch，未改依赖关系） | `98020ca5d104f6dd44a8b84bb770e7de4e678fcc` | `12b99eabb304919ca4e6f88acc03eae61d767ae3`（代码）；含本报告的最终 Head 以交付消息/PR 页面为准 | `12b99ea...`（schema/CI/tests/pin）；随后追加本报告和最终证据文档提交 | `git diff --stat 98020ca..12b99ea`：10 files, 44 insertions, 42 deletions（不含随后追加的文档/证据提交） | https://github.com/odango-chan/ca-schemas/pull/44 |

最终 Descriptor 身份（本轮）：

- SHA-256：`0dc3c79c374586669543ac5ac7fe9ac1c0f7bcf9509ee34b58fda8a71df9add6`
- bytes：`1,241,029`
- Schema Version：`2.2.0`
- Rules Registry Version：`5`
- NAS Messages：`58`（57 dispatchable + 1 envelope wrapper）
- Rules：`833`
- Engine Pin：`aa2a18b1cee7e7da2b90e20e4bb4380ed94aa7b0`

## C. 验收报告

状态严格区分：**PASS** 表示本次实际执行并成功；**FAIL** 表示执行失败；**NOT_RUN** 表示未执行；**SKIPPED** 表示执行框架明确跳过（例如外部 Descriptor 未 provision）。

### C.1 nas-codec

| 检查 | 本地 | GitHub Actions | 结论 |
|---|---|---|---|
| `go build ./...` | PASS | PASS（PR #6 run `49966454177`） | PASS |
| `go vet ./...` | PASS | PASS（同上） | PASS |
| `gofmt -l .` | PASS（无输出） | PASS（同上） | PASS |
| `go test -count=1 ./...`（普通测试） | PASS | PASS（同上） | PASS |
| 完整 Descriptor 测试（`NAS_CODEC_FULL_DESCRIPTOR`/`CA_NAS_DESCRIPTOR`） | PASS | **SKIPPED**（外部 Descriptor 未 provision；workflow 明确发出 notice） | 本地 PASS；CI 不冒充 PASS |
| `go test -count=1 -race ./...` | PASS | PASS（同上） | PASS |
| 关键 Loader 负向测试（role、format、IEI、version、fixed region、cycle、readiness 等） | PASS | 普通测试中包含；完整 Descriptor 负向用例在本轮本地执行 | PASS |
| `FuzzLoadDescriptor` | PASS（10 s，220,414 execs，0 crash） | **NOT_RUN**（未纳入 workflow） | 本地 PASS；CI NOT_RUN |
| 完整 Descriptor `Load` | PASS（58 messages、Registry 5、SHA `0dc3...`） | **SKIPPED**（见上；不是 CI 结果） | 本地 PASS；CI 未执行 |
| 完整 Descriptor Decode/Encode、Rule Interpreter、Presence/Readiness、Security Runtime | NOT_RUN | NOT_RUN | NOT_RUN |

CI 证据：PR #6 pull_request run `49966454177`，head `aa2a18b1cee7e7da2b90e20e4bb4380ed94aa7b0`，结论 `success`。该 run 未执行外部完整 Descriptor 测试；CI 的 notice 与实际 skip 不构成“完整 Codec PASS”。

### C.2 ca-schemas

| 检查 | 本地 | GitHub Actions | 结论 |
|---|---|---|---|
| ProtoBuf 编译（pinned protoc 37.0） | PASS | PASS（PR #44 run `49966709691`） | PASS |
| Python 绑定生成一致性 | PASS（`generate_nas_proto.py --check`） | PASS（同上） | PASS |
| Descriptor 生成一致性 | PASS（pinned protoc、含 identity 和 rule registry projection） | PASS（同上） | PASS |
| Registry 验证 | PASS | PASS（同上） | PASS |
| Rule Metadata 验证 | PASS（`validate_nas_rules.py --check-coverage`） | PASS（同上） | PASS |
| 完整 Descriptor identity 校验 | PASS（`0dc3...`，1,241,029 bytes，2.2.0/5/833） | PASS（生成物检查与 schema tests） | PASS |
| Schema NAS 测试 | 182 tests OK，3 external-DOCX skips | PASS（同上 job） | PASS |
| 全量 ca-schemas unittest | 295 tests OK，9 skips（外部 3GPP 源和其他既有可选门禁） | PASS（registry job） | PASS |
| Registry validator 的 `RESOLUTION` / `CAPABILITY_CALLABLE` | NOT_RUN（输入未 provision） | NOT_RUN（输入未 provision；workflow 明确 notice） | NOT_RUN |
| Codec probe harness `go test -v -count=1 ./...` | PASS（31.1 s，Windows PowerShell 受控构建/身份测试） | **NOT_RUN**（未纳入常规 CI） | 本地 PASS；CI NOT_RUN |
| 完整 Descriptor 集成 `Load(descriptor, LoadOptions{})` | PASS（受控本地 probe，engine `aa2...`，58 messages，回显 `loaded=true`） | **NOT_RUN**（未纳入 CI；workflow 明确说明） | 本地 PASS；CI NOT_RUN |
| 外部 TS 24.501 DOCX 逐表比较 | NOT_RUN | **SKIPPED**（外部 hash-pinned DOCX 未 provision） | NOT_RUN/SKIPPED |
| Pyright | NOT_RUN（本轮未重跑） | NOT_RUN（明确不在 CI） | NOT_RUN |
| 历史 108-rule / 100-rule 子集 | NOT_RUN（未重跑） | NOT_RUN | 仅作为历史诊断，不作为本轮完整 Descriptor 验收 |
| OpenAMSM C-oracle | NOT_RUN | NOT_RUN | NOT_RUN |
| 完整 Descriptor Decode/Encode、Rule Interpreter、Presence/Readiness、Security Runtime | NOT_RUN | NOT_RUN | NOT_RUN |

CI 证据：PR #44 pull_request run `49966709691`，head `12b99eabb304919ca4e6f88acc03eae61d767ae3`，结论 `success`。该 run 是 schema/registry/生成物校验；完整 Descriptor 的 Loader 证据来自 C.3 的受控本地 probe，不是该 CI run。

### C.3 集成（本地受控 probe）

- Descriptor：完整未裁剪 `evidence/nas_schema.descriptor.pb`，SHA-256 `0dc3c79c374586669543ac5ac7fe9ac1c0f7bcf9509ee34b58fda8a71df9add6`，1,241,029 bytes。
- Engine：`odango-chan/nas-codec` commit `aa2a18b1cee7e7da2b90e20e4bb4380ed94aa7b0`，`engine-pin.json`、build-time `-X main.buildEngineCommit`、runtime `git HEAD` 三者一致；worktree clean；Go `go1.26.6`（满足 Go directive 1.26.2）；module replace 为 `../nas-codec-pinned`。
- 执行：`Load(descriptor, LoadOptions{})`。
- 结果：**PASS**；`loaded=true`，`error_offset=null`，`schema_version=2.2.0`，`registry_version=5`，`messages=58`。
- 限制：仅证明 Loader 结构接受；不证明完整 Descriptor 可执行 Decode/Encode，也不证明全部 833 条规则可执行或 Security Runtime 存在。

### C.4 验收状态汇总

- **PASS（本地）**：nas-codec 构建、格式、vet、测试、race、完整 Descriptor Load、fuzz、负向测试；ca-schemas 生成一致性、规则校验、registry 校验、probe harness、完整 Descriptor Load。
- **PASS（CI）**：nas-codec 普通 Go 门禁；ca-schemas 普通 schema/registry/生成物门禁。
- **SKIPPED（CI）**：nas-codec 的外部完整 Descriptor 测试（未 provision）。
- **NOT_RUN**：CI 完整 Descriptor Load（probe 未纳入 CI）、CI fuzz、完整 Decode/Encode、Rule Interpreter、Presence/Readiness、Security Runtime、OpenAMSM C-oracle、外部 DOCX、Pyright、历史子集重跑。
- **FAIL**：上述已执行检查均无 FAIL。

## D. 最终状态

- nas-codec PR #6：**OPEN / Draft**。
- ca-schemas PR #44：**OPEN / Draft**，base 仍为 `feat/nas-qos-flow-bitrate-presence-20261214`。
- 未合并、未转 Ready、未打 Tag、未发布、未修改 `main`、未修改 PR #39～#42。
- 未启动 Phase 2-C；后续阶段保持未开始。
- 本报告不声称完整 Codec 验收；Loader / Registry v5 的本地与 CI 证据已分开记录。
