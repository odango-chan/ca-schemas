# NAS ProtoBuf schema 权利风险独立分析（2026-12-10）

> **文件性质与边界**
>
> - 本文件是对 `packages/ca/protocol/nas/v1/` 的独立权利风险分析，供仓库 owner 决策，**不是法律意见**。
> - 本文件**不构成权利批准**，**不授予任何许可**，**不改变任何权利状态**。`rights_status` 继续为
>   `review-required`（`f70d902` 中的依据：`packages/ca/protocol/nas/v1/README.md:201`、
>   `packages/ca/protocol/nas/v1/evidence/spec-table-8.3.7.1.1.txt:4`、
>   `packages/ca/protocol/nas/v1/evidence/conformance.json:7`；后续提交只应保持该值，不得改为
>   `approved`）。
> - 本文件不改变 PR #39 的 OPEN/Draft 状态、仓库可见性、tag 或分支；不复制 3GPP 规范正文。
> - 分析快照：分支 `feat/nas-proto-schema-validation-20261210`，本地 HEAD 与 `origin` 该分支均为
>   `f70d902`（单 commit，34 files / 9,694 insertions）；PR #39 为 OPEN + Draft，仓库为 PUBLIC。
>   外部规范原文（docx/zip）未提交到本仓库。
> - **行号与计数约定**：本文件中的行号、文件行数、文件大小与测试数量均按 commit `f70d902` 的内容
>   计数（复核命令：`git show f70d902:<path>`）。若 PR head 后续前进（扩展 schema、新增测试/生成物、
>   改写 fixture 等），§2 的计数与部分行号需按新 commit 重新核对；§3.1 的声明冲突与 §4 的方案结论
>   不因新增事实而改变，但方案 C 的实现细节须按当时的测试调整（见 §3.2、§9）。
> - **后续决策与实施状态（2026-12-11）**：在上述独立整改后，owner 已明确选择 Rights 方案 B，并授权在
>   PR #39 内以普通 fast-forward commit 删除当前树中的整表 fixture、改造本地对拍工具/测试和同步文档。
>   旧 fixture 曾存在于公开提交 `f70d902`；本次普通提交不改写历史，因此历史 commit、PR refs、fork
>   或缓存中的旧字节仍可能存在。当前树删除不等于撤回历史披露，也不构成权利批准；`rights_status`
>   继续为 `review-required`.

## 1. 结论摘要

**当前总体权利风险等级：中高**（初步判断，未经法务/权利人书面确认；不是侵权认定）。

1. **没有任何权利已被批准。** 仓库内不存在把 NAS 包标为 `rights_status: approved` 的文件；全部 3 处
   出现均为 `review-required`。`LICENSES/README.md:3` 明确“没有面向仓库所有文件的 blanket license”，
   `LICENSES/README.md:7` 明确“public visibility 不等于复用许可”。
2. **历史最高风险项是整表 fixture。** 初始公开提交 `f70d902` 曾包含
   `packages/ca/protocol/nas/v1/evidence/spec-table-8.3.7.1.1.txt`：它逐行抽取 TS 24.501
   表 8.3.7.1.1 的 21 行及六列结构。该文件现已按 owner 选择的方案 B 从当前树删除；
   表格的选择、顺序与列结构仍可能涉及 3GPP/ETSI 版权或数据库/汇编权，删除不构成法律结论。
3. **历史公开暴露仍然存在。** 仓库为 PUBLIC，旧文件曾存在于公开分支和 PR #39；本次普通提交只
   限制当前版本的后续分发面，不会删除历史 commit、PR refs、fork 或缓存中的旧字节.`f70d902` 上 `conformance.json:7` 的 “no 3GPP specification text is redistributed”
   曾与该暴露冲突；**整改后**该宽口径声明已改为“不复制规范正文 + fixture 是 review-required 事实
   抽取”，措辞冲突已消除，但公开暴露与权利风险本身不变（见 §10）。
4. **其余资产以 CA 自有表达 + 事实元数据为主，风险低到中。** `.proto` 中的 IEI/格式/长度/位坐标/
   枚举码点/条款号是事实；生成物是 protoc 对 CA 自有 `.proto` 的输出（descriptor 中无源注释，见
   §3.3），但大量事实的**聚集合集**仍应与该表抽取物一并做权利审阅，而不是单独放行。
5. **该包当前没有任何发布路径。** 包未注册：无 `manifest.yaml`、无 `source.lock.yaml`，
   `catalog/index.yaml` 中无该包条目；registry 也没有 protobuf contract kind。因此即使权利澄清，
   也仍需先做 registry 扩展才能谈发布（`packages/ca/protocol/nas/v1/README.md:222-229`、
   `docs/nas-proto-schema-validation-20261210.md:43-51`）。
6. **建议：采用方案 C（最小事实集）作为立即可执行的处置；若 owner/法务认为任何整表事实抽取都不
   可接受，则退到方案 B（删除 fixture，本地从外部规范源生成，CI skip）；方案 A 只在取得书面许可或
   仓库转私有后考虑。** 三种方案都要求 `rights_status` 保持 `review-required`，且都不得声称权利已清。

## 2. 资产清单与权利状态

分类图例：

- **CA-authored**：CA 自有表达（注释、规则 ID、文档、脚本、测试）。注意仓库无 blanket license，
  公开可见不等于授权复用。
- **Factual metadata**：从规范可观察到的短事实与标识（IEI 值、格式、长度、位坐标、枚举码点、
  条款号、版本、sha256）。事实本身通常不构成版权客体，但“整表/整批事实的抽取”可能触及汇编/数据库权。
- **Derived extract**：按规范表格结构或图表顺序组织出来的抽取物，争议最大。
- **Generated**：protoc 或工具生成物。
- **External (not committed)**：未提交的外部证据。

### 2.1 已提交资产（`f70d902` 的 34 个文件；行数/大小按该 commit 计数）

| 资产（相对仓库根路径） | 内容与规模（已核验） | 权利分类 | 当前暴露 | 初判 |
|---|---|---|---|---|
| `packages/ca/protocol/nas/v1/nas_options.proto` | 447 行；custom options 词汇表，仅 2 行规范引用 | CA-authored + 少量 fact | 公开 | 低 |
| `packages/ca/protocol/nas/v1/nas_5gsm_common.proto` | 249 行；消息类型/原因值/组件类型等 enum | Factual metadata | 公开 | 低 |
| `packages/ca/protocol/nas/v1/nas_5gsm_ies.proto` | 2,677 行；392 行含 `spec_clause`/`spec_table`；逐 IE 结构与位/长度元数据 | CA-authored 结构 + Factual metadata | 公开 | 低–中（事实聚合） |
| `packages/ca/protocol/nas/v1/nas_5gsm.proto` | 433 行；38 行规范引用；21 个 IE 出现 | CA-authored + Factual metadata | 公开 | 低–中 |
| `packages/ca/protocol/nas/v1/generated/python/nas_*_pb2.py` 与 `*.pyi`（8 个文件） | protoc 37.0 从上述 CA `.proto` 生成；内容为生成代码 + 序列化 descriptor 字节 | Generated（CA 源） | 公开 | 低 |
| `packages/ca/protocol/nas/v1/evidence/nas_schema.descriptor.pb` | 80,934 B；FileDescriptorSet，含 5 个 file（4 个 CA proto + `google/protobuf/descriptor.proto`）；`source_code_info` 为 False | Generated + 第三方 descriptor.proto | 公开 | 低（需 notices） |
| `packages/ca/protocol/nas/v1/evidence/spec-table-8.3.7.1.1.txt` | 27 行；21 行 × 6 列；逐行覆盖表 8.3.7.1.1 全部行 | **Derived extract（整表）** | 公开 | **高** |
| `packages/ca/protocol/nas/v1/evidence/spec-bit-expectations.json` | 115 行；39 个位字段期望、2 个 enum 映射、17 个消息级规则 ID、4 个结构规则短语期望 | Factual metadata + CA 期望短语 | 公开 | 中–低 |
| `packages/ca/protocol/nas/v1/ie-inventory.json` | 16,814 B；21 条 IE 记录（名称/IEI/格式/长度/条款） | CA-authored 事实清单（行选择与顺序同表） | 公开 | 中–低 |
| `packages/ca/protocol/nas/v1/docs/ie-inventory.md` | 71 行；上述清单的中文文档版（21 行表） | 同上 | 公开 | 中–低 |
| `packages/ca/protocol/nas/v1/conditional-rules.json` | 330 行；54 条规则（19 element-layout / 34 conditional / 1 placement），含改写摘要与条款引用 | CA-authored 改写摘要 | 公开 | 中–低（改写需审阅） |
| `packages/ca/protocol/nas/v1/free5gc-mapping.json` | 210 行；Free5GC NAS v1.3.1 的字段/类型标识符与覆盖结论 | 上游开源实现标识符 | 公开 | 低（需确认上游许可/署名） |
| `packages/ca/protocol/nas/v1/docs/free5gc-mapping.md` | 上游实现映射分析 | CA-authored | 公开 | 低 |
| `packages/ca/protocol/nas/v1/docs/design.md` | 258 行；设计/表达力评估；第 242-246 行记录新增规范派生 fixture | CA-authored（含规范改写） | 公开 | 中–低 |
| `packages/ca/protocol/nas/v1/README.md` | 327 行；验证矩阵、权利声明（第 195-210 行）、边界与限制 | CA-authored（含待修正声明） | 公开 | 低（声明风险） |
| `packages/ca/protocol/nas/v1/evidence/toolchain.json` | 61 行；protoc/protobuf/pyright 版本，3 份规范的版本/来源/哈希 | Factual metadata | 公开 | 低 |
| `packages/ca/protocol/nas/v1/evidence/conformance.json` | 39 行；验证范围、非声明、权利声明 | CA-authored | 公开 | 低（声明风险） |
| `packages/ca/protocol/nas/v1/evidence/commands.md` | 130 行；实测命令与结果 | CA-authored | 公开 | 低 |
| `packages/ca/protocol/nas/v1/evidence/pyright-report.json`、`pyright-raw.json` | pyright 结果事实 | Factual metadata | 公开 | 低 |
| `packages/ca/protocol/nas/v1/examples/pdu_session_modification_request_example.py` | 7,026 B；typed 示例 | CA-authored | 公开 | 低 |
| `packages/ca/protocol/nas/v1/pyrightconfig.json` | 291 B；类型检查配置 | CA-authored | 公开 | 低 |
| `scripts/generate_nas_proto.py` | 132 行新增；protoc 生成/`--check` 工具 | CA-authored | 公开 | 低 |
| `tests/test_nas_proto_schema.py` | 755 行；12 个测试类、52 个包测试；第 46 行**无条件**读取 fixture | CA-authored（引用抽取物） | 公开 | 中–低 |
| `docs/nas-proto-schema-validation-20261210.md` | 51 行；仓库级索引与权利/治理声明 | CA-authored（含待修正措辞） | 公开 | 低（声明风险） |
| `.gitattributes` | 2 行相关：`packages/** text eol=lf`、descriptor 二进制保护 | CA-authored | 公开 | 低 |
| `requirements.txt` | `protobuf==7.37.0` 等依赖声明（未提交依赖代码） | Factual metadata | 公开 | 低 |

补充事实：

- 包目录中**没有** `manifest.yaml`、`source.lock.yaml`；`catalog/index.yaml` 无该包条目。
- `.gitignore:1-2` 忽略 `__pycache__/`、`*.py[cod]`；`f70d902` 时工作区 `git status` 干净，磁盘上的
  `__pycache__/*.pyc` **未跟踪、不在该 commit**（打包/交付时仍应排除）；本分析期间工作区出现了
  并行未提交改动，它们不属于 `f70d902`，见 §9。
- 相关 registry 枚举：`catalog/schema-package.schema.yaml:86`（`source.status` 含 `derived`、
  `rights-review-required`）与 `:99-100`（`rights_status` 四值：`approved`/`review-required`/
  `blocked`/`not-applicable`）。本包未注册，这些枚举**不构成本包的权利认定**。
- 发布门禁只接受 `approved`：`scripts/validate_registry.py:267`、`scripts/package_release.py:39`；
  `CONTRIBUTING.md:22-23` 要求 release 具备 `publication.rights_status: approved`。

### 2.2 外部证据（未提交，仅本地使用）

| 外部资产 | 记录位置 | 权利/暴露状态 |
|---|---|---|
| 3GPP TS 24.501 V19.6.2，`24501-j62-ch8-ch9.docx`（421,924 B，sha256 `c9529ab7…ebcbcc`） | `evidence/toolchain.json:27-38` | **未提交**；来源是 OpenAMSM upstream 快照（`toolchain.json:32`），不是官方 3GPP 下载；上游镜像本身的权利/来源需 owner 关注 |
| 3GPP TS 24.007 V19.5.0（`24007-j50.zip`） | `evidence/toolchain.json:39-49`；3GPP FTP URL | **未提交**；公开 3GPP 归档，仓库无哈希 |
| 3GPP TS 24.008 V19.5.0（`24008-j50.zip`） | `evidence/toolchain.json:50-59`；3GPP FTP URL | **未提交**；同上 |
| Free5GC `github.com/free5gc/nas v1.3.1`（Go module cache） | `free5gc-mapping.json:1-9` | **未提交**；仅标识符映射，需确认上游许可与署名要求 |

外部规范未提交意味着仓库不再分发规范全文；但**派生的 fixture 已提交**，这正是 §3 的冲突点。
`README.md:205-210` 已正确声明外部证据未提交；该声明不能覆盖已提交的 fixture。

## 3. 具体冲突点

### 3.1 “不复制规范文本”的声明与整表抽取 fixture 不一致

四处措辞范围不同，互相不能自洽：

| 位置 | 原文（CA-authored） | 问题 |
|---|---|---|
| `packages/ca/protocol/nas/v1/README.md:198`（`f70d902`） | “It does not reproduce 3GPP specification text” | 与同 commit 提交的整表逐行抽取直接冲突；“specification text”包含表格，不限于正文 |
| `evidence/conformance.json:7` | `no 3GPP specification text is redistributed` | 仓库 PUBLIC + 分支已推送，事实层面已在公开分发；此句在分析收尾时仍然存在 |
| `evidence/spec-table-8.3.7.1.1.txt:3` | “no specification prose is reproduced” | 只主张“prose/正文”；表格是否属于 prose 存疑，窄口径可能成立，但不能用来支撑 README/conformance 的宽口径 |
| `tests/test_nas_proto_schema.py:614`（`f70d902`） | “The fixture is a literal excerpt of table 8.3.7.1.1” | 测试自己的描述直接承认是对整表的摘录 |
| `docs/nas-proto-schema-validation-20261210.md:39` | “不复制规范正文” | 同 `prose` 窄口径；不能外推为“无第三方权利内容” |

结论：fixture 头部注释（`spec-table…txt:3`）的 `prose` 限定在字面上可辩护，但 README、conformance
与 PR 索引中的“specification text / 正文”表述**不能同时成立**，必须在任何后续提交中修正。修正措辞
本身不消除风险，只是不再作无依据的宽泛声明。

**状态更新（整改后，2026-12-10）**：本分支已按本节建议修正措辞——
`README.md` 删除了宽口径 “It does not reproduce 3GPP specification text”，改为“committed table
extract 与包同享 `review-required`、权利待 owner 决定”并链接本文件；`conformance.json` 与
`docs/nas-proto-schema-validation-20261210.md` 改为“不复制规范正文；committed table fixture 是
事实抽取，权利状态同样 `review-required`”；fixture 头部明确它是 “derived extract” 且
`rights_status: review-required`；测试新增 `test_type_reference_column_maps_to_schema_clause`
（有意使用 Type/Reference 列，见 §3.2）。因此 §3.1 的**声明冲突已在措辞层面消除**，但风险本身
未消除：整表抽取仍在公开仓库/分支历史中，owner 决策与 §4 的方案选择不变。整改后的实测状态见 §10。

### 3.2 冲突的实质：事实 vs 表格表达/汇编

- **事实层（通常不受版权保护）**：IEI 十六进制值（28、59、55、B-、13、7A、…）、格式（V/TV/TLV/
  TLV-E）、长度（1、2、3、3-15、7-65538、6-n）、Presence（M/O）、位坐标、枚举码点、条款号
  （9.2、9.11.4.1、8.3.7.1.1 等）。
- **表达/汇编层（争议区）**：该表 21 行的**选择**（恰好覆盖该表全部行）、**行顺序**、**6 列列结构**，
  以及 Type/Reference 列中“IE 名 + 条款号”的整列组织。即使每个单元都是事实，把一张表整表复制出来
  仍可能被主张为复制“实质部分”，或落入数据库/汇编保护（不同法域结论不同，需法务判断）。
- 在 `f70d902` 中，该 fixture 的 Type/Reference 列在测试里**未被使用**：
  `tests/test_nas_proto_schema.py:637`（快照行号；锚点是 `SpecDerivedComparisonTests.spec_rows`
  返回行的解构语句）将其解构为 `_reference` 后丢弃，因此在该快照上方案 C 删除该列是零断言改动。
  **整改后**新增了 `test_type_reference_column_maps_to_schema_clause`，明确把 reference 的
  “IE 名 + 条款号”与 schema 的 `(nas_ie).clause`/字段 `spec_clause` 对拍。这提高了规范一致性
  验证强度，但也把测试绑定到表格表达层的列结构：方案 C（删除该列）现在需要同步调整该测试；方案 B
  （删除整表 fixture）成本不变且更彻底。该测试的存在本身不改变 fixture 的权利风险。
- 注意：`ie-inventory.json` / `docs/ie-inventory.md` 也承载同一批 21 条事实，且行选择与顺序与规范表
  一致；它们的**列结构与表述是 CA 自有的**，因此风险低于 fixture，但并非“零风险”。`design.md:242-246`
  也明确记录了 fixture 是“由规范文本/图表独立编码”的派生件。

### 3.3 生成物与 CA-authored 部分：低风险的依据（已核验）

- 8 个 `generated/python/*` 文件由 protoc 37.0 从 4 个 CA-authored `.proto` 生成；文件头是标准
  “Generated by the protocol buffer compiler. DO NOT EDIT!”，不含规范正文。
- `evidence/nas_schema.descriptor.pb` 经解析确认：`source_code_info` 仍为 False（**不含**源注释）。
  **整改后**规则注册表（55 条规则，含 CA 改写的 rule summary）嵌入 `(nas_file).rules` 并随
  descriptor 序列化，因此“descriptor 不含规则摘要（prose）”这一旧结论**不再成立**。descriptor
  现包含 CA 自有的派生文本（不是规范原文），生成物中的派生文本面扩大，应按 §9/§10 纳入权利审阅；
  `TS 24.501` 字符串仍是条款引用事实，规则 ID 仍是 CA 自造标识符。因此“生成物 = CA 自有 + 事实”
  的定性仍成立，但“无派生文本”不再成立。
- 但 descriptor 的 FileDescriptorSet 含 `google/protobuf/descriptor.proto`（`--include_imports`
  的结果）。该文件属 Google protobuf 项目、按其自身许可分发；若未来公开分发 descriptor，需在
  `THIRD_PARTY_NOTICES.md` 增加 protobuf 的许可/署名说明。当前仓库没有覆盖这一项。
- `.proto` 注释与 `conditional-rules.json` 摘要是对规范规则的 CA 改写/转述。本次抽检未发现逐字
  复制，但**未穷尽比对**；改写类内容仍应由权利审阅者抽查其与原规范措辞的接近程度。

### 3.4 规范版本、来源与哈希是事实，不是授权

`toolchain.json` 记录版本、文件名、sha256、来源 URL/快照路径；`docs/versioning-and-provenance.md:25`
已正确指出“哈希证明字节一致，不证明作者身份、来源、正确性或再分发许可”。不要把 toolchain 记录
理解为权利证据。`docs/publication-and-rights.md:22` 也明确：不能假定源仓库的软件许可覆盖规范派生
文件中的第三方版权声明。

### 3.5 “禁止再分发”与公开仓库现状的冲突

- 仓库 PUBLIC（已核验），PR #39 的 head 分支 `f70d902` 已在 origin，fixture 现在即可被任何人获取。
- 因此方案 A 中的“禁止再分发/发布”只能是**对 CA 及后续消费者**的政策约束，不能撤回已发生的公开
  披露；任何“未再分发”的声明都不应继续出现。
- 历史暴露先例：`docs/publication-and-rights.md:26` 已记录本仓库曾因公开 PR 暴露未授权 payload，
  说明“公开历史、PR refs、fork、缓存、CI artifact 可能仍保留旧字节”，需要 owner 评估并协调清理。
  本包的 fixture 属于同类暴露，且发生在单 commit 的 Draft 分支上——现在处置成本最低。

### 3.6 现有通知/政策对 NAS 包的覆盖不足

- `THIRD_PARTY_NOTICES.md:3` 只提到“3GPP 规范与相关 OpenAPI 文档”的权利和已移除的 OpenAPI/MAS
  Owner 文件，**未提及** NAS 表抽取 fixture 或 protobuf descriptor 内嵌组件。
- `LICENSES/README.md:3,5,7` 声明无 blanket license、不同文件权利不同、不要假定公开可见可复用；
  `CONTRIBUTING.md:15` 要求每个包声明 license/再分发权利与 notices。NAS 包目前没有 manifest，
  也没有包级 notices，因此这些要求尚未被满足（这正是 `review-required` 的含义）。
- 综合：`review-required` 是当前唯一正确的状态；`not-applicable` 会错误暗示“无第三方内容”，
  且发布门禁只接受 `approved`（`scripts/package_release.py:39`），不存在“用 not-applicable 绕过”
  的合法路径。

## 4. 处理方案 A/B/C

以下方案都**不改变** PR #39 的 OPEN/Draft 状态，都要求 `rights_status` 保持 `review-required`，
都不构成权利批准；三种方案都需要 owner 的书面决定。

### 方案 A — 保留 fixture，明确标注权利待定，禁止再分发/发布，等待 owner 书面决定

**做法**

- 不删除、不改写 fixture；在 fixture 头部、`README.md:195-210`、`conformance.json:7` 统一改为
  准确表述：“CA-authored derived schema；fixture 是对规范表的事实抽取，权利状态 `review-required`，
  未经书面许可不得再分发/发布”；
- 在 owner 决策记录中写明风险接受（或拒绝），在此之前 PR 保持 Draft；
- 不注册、不 release、不打 tag。

**优点**

- 测试与 CI 零改动：52 个包测试保持当前状态；独立对照证据（descriptor vs 规范派生 fixture）继续在
  CI 中运行（`validate.yml:24-25` 会执行 `tests/test_nas_proto_schema.py`）。
- 可逆，给 owner 留出与法务/权利人沟通的时间；不需要新工具链。

**缺点/风险**

- **不能消除已发生的公开披露**：仓库 PUBLIC、分支已推送，“禁止再分发”无法执行。
- README/conformance 的宽泛声明若不修正就是错误陈述；修正后仍保留高风险资产。
- 风险随时间累积：越晚决定，若最终需要删除，历史/缓存/fork 的清理成本越高（参见 `docs/publication-and-rights.md:26`）。
- 若未来有外部消费者复制 fixture，责任面扩大。

**对测试和 CI 的影响**

- 0 改动；CI 仍执行 fixture 断言（当前 CI 形态 151 tests / 8 skipped，含该 fixture 测试）。
- 无新增依赖、无 skip 变化。

**是否仍可继续 OPEN Draft**

- **可以**，但前提是：(a) 立即修正 §3.1 的措辞；(b) owner 以书面形式记录“知悉公开披露并接受/
  暂缓处置”；(c) 继续禁止 merge/release/tag。否则 Draft 状态本身不能算作风险可控。

### 方案 B — 从仓库移除 fixture，测试改为本地从外部规范源生成（sha256 校验），CI 跳过该断言

**做法**

- 删除 `evidence/spec-table-8.3.7.1.1.txt`（以及其在分支历史中的出现，若 owner 授权改写分支）；
- 新增本地工具（例如 `scripts/generate_nas_spec_fixture.py`）：从外部取得的规范源（docx/导出表）
  生成对照数据；生成前必须校验 `toolchain.json` 记录的 sha256（TS 24.501：`c9529ab7…ebcbcc`），
  不匹配则拒绝；生成物只落在本地、不入库；
- `tests/test_nas_proto_schema.py`：
  - 把 `:45-46` 的无条件读取改为惰性/可选读取（否则文件删除后 **module import 即失败**，整个
    test 模块在 `unittest discover` 中报错，CI 会红）；
  - 把 `test_spec_table_fixture_matches_descriptor` 改为 env-gated（例如沿用现有先例
    `CA_OPENAMSM_SOURCE_ROOT`（`tests/test_standard_ref_uniqueness.py:229`）或
    `CA_R19_STANDARD_DIR`（`tests/test_capability_inventory.py:17`）的模式），CI 无外部源时
    `skipTest`，本地有源时执行；
  - 保留 `ie-inventory.json` 作为 CI 内的断言来源（`IeiCompletenessTests` 继续运行）；
- 更新 README/design/PR 文档中“PASS（descriptor 与规范派生 fixture 对拍）”的表述为“本地可复现、
  CI 不执行”。

**优点**

- 从**今后**的分发面移除最高风险资产；仓库不再包含整表抽取物。
- 与现有“外部规范不提交、只记录版本/哈希”的政策一致（`README.md:205-210`）。
- CI 保持绿色（skip），不需要在公共 CI 中获取 3GPP 文档。

**缺点/风险**

- 已发生的公开披露不会消失；除非 owner 授权改写公开分支历史（高风险操作），旧 commit/PR refs/
  fork 仍可能保留 fixture。
- **独立对照能力下降**：`design.md:242-246` 引入 fixture 的目的，是避免 inventory 与 descriptor
  共享同一误读而“双向自洽”通过。B 之后 CI 只剩 inventory↔descriptor 的自洽比对；独立核对只在
  本地/评审者环境可复现，不能作为 CI 证据。
- 需要新工具与人工纪律（外部源获取、哈希校验、本地运行），且 docx 来源是 OpenAMSM 快照
  （`toolchain.json:32`），本地抽取的准确性依赖该快照。
- 删除后必须同步修改多处“PASS/证据”表述（README 验证矩阵、`docs/design.md`、PR 描述），否则产生
  新的陈述不一致。

**对测试和 CI 的影响**

- 包测试：1 个测试变为 env-gated（本地完整 52 个仍可跑；CI 形态该测试 skip）。
- 仓库测试计数：按当前 `commands.md:71-80` 的计数方式，CI 形态的 skip 数 +1（8 → 9，未计其他变化）；
  本地有外部源时为 52/52。
- 必须与 fixture 删除**同一次提交**修改测试加载方式；否则 CI import 失败。
- 无 protoc 相关影响（protoc 跳过逻辑不变）。

**是否仍可继续 OPEN Draft**

- **可以**，且是最保守的姿态；但需要 owner 明确授权删除证据文件并接受“CI 不再独立对照规范”。
  删除本身属于 PR 作者可执行的范围内，但会改变 `design.md`/README 的证据主张，须与文档修订同批。

### 方案 C — 将 fixture 改写为仅含不可争议的最小事实（IEI 十六进制与格式/长度数字），去掉表格行文结构与 Type/Reference 列，并调整测试断言

**做法**

- 用最小事实表示替换现 fixture（不保留表格列结构/行文）：例如 21 条记录，每条仅含
  `iei`（十六进制或 null）、`format`（V/TV/TLV/TLV-E）、`length`（min/max 或 `n` 尾界），可平铺为
  JSON 或简单 `key=value` 行；**删除** Type/Reference 列（在 `f70d902` 中被测试丢弃，见 `:637`；
  若并行改动提交了使用该列的新测试，则需同步调整该测试）；
- 同步修改 `test_spec_table_fixture_matches_descriptor`（`f70d902` 中为 `:632-668`）：按记录位置
  比对 descriptor 的 IEI/格式/长度（并保留 21 条计数校验）；名称/Presence 的独立比对从该方法移除，
  由 `IeiCompletenessTests`（`f70d902` 中为 `:482-549`）继续覆盖；
- 修正 fixture 头部与 README 的声明为“最小事实集，不含表格结构；权利待定”。

**优点**

- 去掉表格的**表达/汇编层**（列结构、行文、Type/Reference 整列、整表外观），只保留数值事实；
  与“事实通常不受版权保护”的主张一致。
- 保留 CI 中的**独立数值对照**，覆盖最容易出错的事实：IEI、格式、长度（此前独立复核实际修正过
  11-bit 字段、3-bit 类型、4-bit IEI 等问题，`design.md:216-246`）。
- 改动最小、无 CI skip、无新依赖、无外部源获取要求；测试仍可在 CI 中运行。

**缺点/风险**

- **残余风险不可忽略**：记录的仍是该表 21 行的**全部内容**（选择与顺序），在数据库/汇编权或
  “实质部分”主张下仍有争议；“不可争议的最小事实”是工程判断，不是法律结论，必须由 owner/法务
  书面接受残余风险。
- 测试独立性略降：CI 中名称/Presence 只由 inventory 自洽校验，独立核对只剩 IEI/格式/长度。
- 旧版整表 fixture 仍存在于 `f70d902` 的公开历史（除非 owner 授权改写分支历史），本次改写只限制
  今后的分发面。
- 仍需同步修正 README/conformance/design 中“不复制规范文本”“独立 fixture”等表述，使其与新的
  最小事实集一致。

**对测试和 CI 的影响**

- 1 个测试方法 + 1 个 fixture 文件 + 相关文档措辞；无 skip、无新依赖、无 protoc 影响
  （若并行新增的 Type/Reference 测试被提交，则再增加 1 个测试的调整）。
- 包测试数不变（52，按 `f70d902`）；CI 行为不变（151 tests / 8 skipped），但该测试覆盖的字段集合
  缩小（名称/Presence 不再由独立 fixture 校验）。
- 若最小事实文件选用 JSON，`tests:46` 的读取方式可保持不变（仍是本地文件，只是内容/结构改变），
  改动面更小。

**是否仍可继续 OPEN Draft**

- **可以**，这也是改动最小、可立即在 Draft 中继续评审的路径；前提是 owner 明确接受“最小事实集的
  残余汇编/数据库权风险”，并授权同步修正声明措辞。

### 方案对比速览

| 维度 | A（保留+标注） | B（删除+本地生成+CI skip） | C（最小事实集） |
|---|---|---|---|
| 是否移除整表抽取 | 否 | 是 | 是（保留数值事实） |
| 已发生的公开披露 | 不撤回 | 不撤回（除历史改写） | 不撤回（除历史改写） |
| CI 独立对照 | 保留（全部字段） | 失去（本地可复现） | 保留（IEI/格式/长度） |
| 测试/CI 改动量 | 0 | 大（1 skip + 加载方式 + 新工具/文档） | 小（1 测试 + fixture + 措辞） |
| 残余权利风险 | 高 | 低（当前树已删除；历史披露仍存） | 中（需 owner 接受） |
| 可继续 OPEN Draft | 可以（需措辞修正） | 可以（owner 已授权并实施） | 可以（需授权改写） |

## 5. Owner 决策与剩余事项

**Owner 决策：采用方案 B（2026-12-11）。** 本节原先对 C 的推荐已被该决定取代。

落实要求：

1. 从当前 Git 树删除整表 fixture，不保留由该表生成的仓库内副本。
2. 本地对拍只接受 `toolchain.json` 指定的 OpenAMSM 内部快照，先校验完整 SHA-256，再从固定 table index 45 生成临时数据。
3. 临时 fixture 必须写到仓库目录之外；CI 不配置外部 DOCX，因此跳过两项表格依赖测试。
4. 保留 `ie-inventory.json` 与 `spec-bit-expectations.json` 的既有 schema/descriptor 检查；不得将它们描述为外部来源在 CI 中重新核验的证据。
5. `rights_status` 继续为 `review-required`；不增加 license、不改为 approved/not-applicable、不注册、不发布、不打 Tag。

方案 B 的限制：删除当前树中的文件只限制今后当前版本的分发面，**不会撤回此前公开提交、PR refs、fork 或缓存中的字节**。本轮不执行 force-push 或历史改写；如需历史清理，必须另行明确授权并评估公开仓库的影响。

### 仍待处理的权利事项

- 由 owner/法务确认 3GPP/ETSI 对 schema 派生事实、descriptor 内嵌组件及未来发布的权利要求。
- 补充适用的 third-party notices / license 说明，尤其是 Google `descriptor.proto`。
- 在任何注册、发布、tag 或再分发前，完成书面权利批准；本次选择 B 不等于批准。

### 负责人决策状态

- #2 再分发：已选择 B；当前 Git 树删除整表 fixture。
- #3 历史暴露：本轮不授权改写公开历史；旧字节仍可能存在于 commit、PR refs、fork 与缓存。
- #4 表现状处置：已授权按 B 删除当前树文件并改造测试。
- #6 状态值：确认继续 `review-required`。
- #8 书面结论：本次选择记录在本文件 §5、§11；这不是法律许可或权利批准。
- #1 权利/许可、#5 未来发布条件、#7 第三方通知仍待后续权利审阅。

### 仍待负责人/权利审阅者决定的事项

1. **权利/许可**：是否已取得 3GPP/ETSI 的书面许可，或法务意见认定该抽取属于不受保护的事实/可
   接受的引用？决定与依据记录在哪个受控文件（参考 `docs/first-release-approval.md` 的书面签署
   形式）？
2. **再分发**：是否允许公开仓库/PR 继续包含整表 fixture 及其历史？若不，选 B 或 C，并明确“公开
   可见已发生”这一事实。
3. **公开历史暴露**：是否接受 `f70d902` 已在 origin、PR #39 refs/forks/缓存可能保留旧字节？是否
   授权改写该公开分支历史、或按 `docs/publication-and-rights.md:26` 的流程协调清理？由谁执行、
   何时执行、如何留痕？
4. **表现状处置**：是否授权在本 PR 内删除（B）或改写（C）fixture？删除后是否需要保留受控本地副本？
5. **发布可能性**：该包是否永远只做技术验证（不注册、不发布）？若未来要注册/发布，需要哪些
   额外材料（license、notices、署名、registry schema 扩展），由谁负责？
6. **状态值**：确认 `rights_status` 继续 `review-required`；明确不使用 `not-applicable`（会错误
   暗示无第三方内容）也不使用 `approved`（无任何依据）。
7. **第三方通知**：是否更新 `THIRD_PARTY_NOTICES.md` / `LICENSES/README.md`，补充（a）3GPP 表
   事实抽取的说明与待定状态，（b）descriptor 内嵌 Google `descriptor.proto` 的 protobuf 许可/署名？
8. **书面结论**：由谁、在哪个文件、以何种形式记录“owner 已阅读本分析并作出决定”？本文件本身
   **不是**该决定，也不得被引用为权利批准。

## 6. 对 PR #39 的影响

**硬性约束（本分析不改变，也不得被后续操作改变）**

- PR #39 必须保持 **OPEN + Draft**；不 merge、不 close、不 release、不打 tag。
- 不改变仓库可见性（当前 PUBLIC）；不删除分支。
- 允许经 owner 选择的方案 B 以普通 fast-forward commit 更新当前 PR 分支；不 force-push、不改写历史。

**已核验的 PR/仓库快照（2026-12-10）**

- `gh pr view 39`：`state=OPEN`、`isDraft=true`、head=`feat/nas-proto-schema-validation-20261210`、
  base=`main`；URL `https://github.com/odango-chan/ca-schemas/pull/39`。
- `gh repo view odango-chan/ca-schemas`：`visibility=PUBLIC`、`isPrivate=false`。
- `git ls-remote --heads origin feat/nas-proto-schema-validation-20261210` → `f70d902`，与本地 HEAD
  一致；`git tag` 为空；fixture 不在 `main`（`git cat-file -e main:…spec-table…` 失败）——fixture
  目前只通过该 Draft 分支/PR 暴露。

**本轮方案 B 实施的影响**

- 本次变更不再是 docs-only：会删除当前树中的整表 fixture，并修改测试、工具、CI 与说明文档。
- PR #39 仍保持 OPEN / Draft；不因此转 Ready、不合并、不注册、不发布、不打 Tag。
- 当前树删除 fixture 不等于撤回历史公开披露；本轮不 force-push、不改写公开历史。
- 本文件仍只记录风险与决策，不得被用来暗示 “rights cleared”。
- 任何针对历史暴露的清理（改写公开分支、联系 GitHub、清理 forks）都属于高风险且需 owner 明确
  授权的操作，不在本轮的允许范围内。

## 7. 复核者可验证的断言

以下断言均可在仓库根目录用只读命令复核（路径相对仓库根；行号按 `f70d902`，用
`git show f70d902:<path>` 可在后续提交偏移时定位原文）：

1. **`rights_status` 未变为 approved**：
   `grep -rn "rights_status" packages/ca/protocol/nas/v1` 只应有 3 处（README:201、fixture:4、
   conformance.json:7），全部包含 `review-required`，无 `approved`。
2. **fixture 头部声明存在**：`grep -n "no specification prose is reproduced" packages/ca/protocol/nas/v1/evidence/spec-table-8.3.7.1.1.txt` → 第 3 行。
3. **测试自述为整表摘录**：`grep -n "literal excerpt" tests/test_nas_proto_schema.py` → `f70d902` 中为
   第 614 行（锚点：`SpecDerivedComparisonTests` 类 docstring；后续提交可能偏移）。
4. **fixture 结构与规模**：行数 27；数据行 21；每行按 `|` 分割为 6 段
   （`python -c` 或 `awk -F'|' 'NF==6'` 统计；测试解析逻辑在 `f70d902` 的
   `tests/test_nas_proto_schema.py:620-630`，锚点 `SpecDerivedComparisonTests.spec_rows`）。
5. **Type/Reference 列在 `f70d902` 快照中未被使用**：`grep -n "_reference" tests/test_nas_proto_schema.py` →
   `f70d902` 中为第 637 行，解构后丢弃。**整改后**已新增使用该列的
   `test_type_reference_column_maps_to_schema_clause`；方案 C 需同步调整该测试（见 §10.1）。
6. **fixture 被无条件加载**：`grep -n "SPEC_TABLE = " tests/test_nas_proto_schema.py` → 第 46 行
   模块级 `read_text()`；删除 fixture 而不改测试会导致 `unittest discover` 在 import 阶段报错
   （方案 B 必须同批修改加载逻辑）。
7. **descriptor 不含源注释（`f70d902` 快照）**：
   `python -c "..."` 解析 `evidence/nas_schema.descriptor.pb` 后 `source_code_info` 为 False；
   该快照中 `conditional-rules.json` 的摘要句在 descriptor 中出现次数为 0；文件列表含 5 个 file
   （4 个 CA proto + `google/protobuf/descriptor.proto`）。**整改后**规则注册表已嵌入 descriptor
   （见 §10.2），该断言中的“摘要出现次数为 0”不再适用；`source_code_info` 与 5 个 file 的结论仍成立。
8. **外部规范未提交**：`git ls-files` 中无 `.docx`/`.zip`/`.pdf`（计数 0）；
   `evidence/toolchain.json:37` 声明 docx 未提交；哈希/来源见 `:27-38`。
9. **该包未注册、无发布路径**：`Test-Path packages/ca/protocol/nas/v1/manifest.yaml` →
   False；`source.lock.yaml` → False；`catalog/index.yaml` 中无 `protocol`/`nas` 条目；`git tag` 为空。
10. **PR 与仓库状态**：`gh pr view 39 --json isDraft,state` → `true`/`OPEN`；
    `gh repo view odango-chan/ca-schemas --json visibility` → `PUBLIC`；
    `git ls-remote --heads origin feat/nas-proto-schema-validation-20261210` → `f70d902`。
11. **本文件的改动范围**：本文件只新增 `docs/nas-rights-risk.md`，不修改其他文件。复核其自身提交时，
    `git show --name-only <commit>` 应只包含该路径。若该 PR 或工作区还有其他并行改动（例如 schema
    扩展、新增测试、生成物更新），它们不属于本文件，需按 §9 的失效条件单独评审，不能与本文件的
    权利结论混为一谈。
12. **声明不一致可定位**：`grep -rn "does not reproduce\|no 3GPP specification text is redistributed\|不复制规范正文" packages/ca/protocol/nas/v1 docs/nas-proto-schema-validation-20261210.md`
    → 在 `f70d902` 为 README:198、conformance.json:7、docs/nas-…:39（以及 fixture 的 `prose` 变体）。
    **整改后**该命令应**无输出**（README 的宽口径声明已删除；conformance 与仓库级索引已改为
    “不复制规范正文 + fixture 是 review-required 事实抽取”）；若重新出现宽口径声明，视为回退，
    见 §10。

## 8. 附注：本文件未做的事

- 未对 3GPP/ETSI 的文本做法律定性，未引用或复制任何规范正文/表格行。
- 未修改 `rights_status`，未添加 license，未创建 manifest/catalog 条目。
- 未删除、改写、移动任何 fixture 或测试；未执行 git 写操作（push/merge/tag/branch 变更）。
- 未评估 Free5GC 上游许可证的具体条款，也未逐字比对所有 `.proto` 注释与规范原文（仅抽检）；
  这两项留给权利审阅者在 owner 决策流程中完成。

## 9. 适用快照与失效条件

本文件以 commit `f70d902`（PR #39 分析时的 head）的文件内容为准确认。以下任一变更发生时，本文件的
§2 计数、§3 的部分行号与 §4 的实施成本需要按新 commit 重新核对/更新，但 §1 的风险定级、§3.1 的声明
冲突与 §4 的三方案取舍不作扩大解释：

1. `evidence/spec-table-8.3.7.1.1.txt`、`README.md`、`evidence/conformance.json` 或
   `docs/nas-proto-schema-validation-20261210.md` 中任一权利/声明文字被修改；
2. schema 扩展（新增 IE、custom options、生成物、descriptor）——需重新计数，并复核生成物是否仍
   不含规范正文/源注释。**特别注意**：本分析期间工作区已出现“把规则 registry 连同 CA 改写的 rule
   summary 嵌入 `nas_options.proto` 并序列化进 descriptor”的方向；若该方向被提交，§3.3 中
   “descriptor 不含规则摘要（prose）”的结论将不再成立（这些摘要仍是 CA 改写文本而非规范原文，
   但生成物中的派生文本面明显扩大），必须按新 commit 重跑 §3.3 的核验并纳入权利审阅范围；
3. 测试新增/修改，尤其是新增对整表或 Type/Reference 列的依赖（本分析期间工作区曾出现这类并行
   改动）；
4. 任何注册、发布、打 tag 或仓库可见性变更；
5. `LICENSES/`、`THIRD_PARTY_NOTICES.md`、`CONTRIBUTING.md` 中的许可/通知政策变更。

在上述变更发生前，本文件的结论仅适用于 `f70d902`。任何情况下，本文件都不把
`rights_status` 改为 `approved`；唯一可以改变该值的路径是 owner 按 §5 清单作出**书面**决定，
并留下可复核的记录。

**注意**：§9 列出的第 1、2、3 类变更已在 PR #39 的整改中发生（声明措辞、schema/descriptor/
规则注册表、测试）。因此 §2 的计数与 §3.3 的“无派生文本”结论以 `f70d902` 为历史快照，
当前状态以 §10 为准；§1 的风险定级、§3.1 的冲突结论与 §4 的三方案取舍仍然适用。

## 10. 整改后状态更新（PR #39 当前分支，2026-12-10）

本节按整改后的工作区实测，补充/修正 §2、§3.1、§3.2、§3.3 与 §7 中已过时的计数和结论。
**本节不构成权利批准**：`rights_status` 仍为 `review-required`，风险定级与 §4 的方案选择不变。

### 10.1 已落实的措辞与证据修正

- `packages/ca/protocol/nas/v1/README.md`：删除 “It does not reproduce 3GPP specification
  text”，改为指向 `docs/nas-rights-risk.md` 并声明 `rights_status` 保持 `review-required`、
  不声称权利已批准。
- `evidence/conformance.json`：`rights_status` 明确“CA-authored derived schema；committed
  `spec-table-8.3.7.1.1.txt` 是事实抽取，权利状态同为 review-required；不复制规范正文；
  未授权发布/再分发”。
- `docs/nas-proto-schema-validation-20261210.md`：权利段改为同样的口径并链接本文件。
- `evidence/spec-table-8.3.7.1.1.txt` 头部：明确该文件是 derived extract、`rights_status:
  review-required`、未授予许可；不再只以 “no specification prose” 作为权利依据。
- 测试新增 `test_type_reference_column_maps_to_schema_clause`（Type/Reference → schema clause
  映射），并保留对整表 21 行的比对；`tests/test_nas_proto_schema.py` 现有 77 个测试，全仓
  176 个测试通过（本地作者环境）。

### 10.2 schema / descriptor / 生成物的新事实

- 规则注册表（55 条规则，含 CA 改写的 `summary` 与结构化 `length_width`/`alternate_iei`
  参数）已嵌入 `nas_options.proto` 的 `(nas_file).rules`，并随
  `evidence/nas_schema.descriptor.pb` 序列化；`conditional-rules.json` 是生成投影。
- 因此 §3.3 的旧结论“descriptor 不含规则摘要”不再成立：descriptor 现在包含 CA 自有的派生
  文本与结构化元数据。它**仍不含** 3GPP 规范正文或源注释（`source_code_info` 为 False），
  但派生文本面扩大，应纳入同一轮权利审阅。
- descriptor 当前为 5 个 file（4 个 CA proto + `google/protobuf/descriptor.proto`），
  大小约 104 KB；`google/protobuf/descriptor.proto` 的许可/署名要求仍然成立，见 §3.3/§3.6。
- 测试数量由 52 增至 77（package）/ 176（全仓）；计数变化不改变权利结论。

### 10.3 风险结论（更新后）

1. **定级仍为中高（历史披露风险尚存）**。原先的整表 fixture 已从当前树删除，但此前公开 commit 的字节没有被撤回；因此只能降低今后当前版本的分发面，不能声称公开暴露已消失。

2. **未新增风险类型**：整改新增的是 CA 自有结构化元数据与规则摘要（非规范原文），但
   descriptor 的派生文本面扩大，需在权利审阅中一并评估。
3. **发布路径仍不存在**：包未注册、无 manifest/source.lock、catalog 无条目；registry 的
   protobuf 扩展仍只是提案（`docs/registry-protobuf-extension.md`）。权利确认前不得注册/发布。
4. **Owner 已选择 B**；当前实施边界与历史披露限制见 §5、§11。方案 A 不考虑，除非另行取得书面许可或改变仓库可见性并完成权利审阅。

### 10.4 历史快照可复核命令

以下命令针对本分析形成时的旧快照；当前树的 Rights B 状态以 §11 为准。

```console
# 1) rights_status 仍为 review-required，无 approved
grep -rn "rights_status" packages/ca/protocol/nas/v1
# 2) 宽口径声明已消除（应无输出）
grep -rn "does not reproduce\|no 3GPP specification text is redistributed" packages/ca/protocol/nas/v1
# 3) fixture 头部明确 derived extract + review-required
grep -n "derived extract\|rights_status" packages/ca/protocol/nas/v1/evidence/spec-table-8.3.7.1.1.txt
# 4) 规则注册表随 descriptor 序列化（55 条规则）
python -c "import sys; sys.path.insert(0,'packages/ca/protocol/nas/v1/generated/python'); from google.protobuf import descriptor_pb2; import nas_options_pb2 as o; ds=descriptor_pb2.FileDescriptorSet(); ds.ParseFromString(open('packages/ca/protocol/nas/v1/evidence/nas_schema.descriptor.pb','rb').read()); f=[x for x in ds.file if x.name=='nas_options.proto'][0]; print(len(f.options.Extensions[o.nas_file].rules))"
# 5) 包仍未注册、未发布
python -c "import pathlib; p=pathlib.Path('packages/ca/protocol/nas/v1'); print((p/'manifest.yaml').exists(), (p/'source.lock.yaml').exists())"
```


## 11. Owner 选择方案 B 后的实施记录（2026-12-11）

Owner 已明确选择方案 B。本节记录本轮实现边界；GitHub Actions run 48694353595（commit `68533fab`）已验证该整改：`nas-proto-schema` 与 `registry` 两个 job 均 SUCCESS。

- 当前版本删除 `packages/ca/protocol/nas/v1/evidence/spec-table-8.3.7.1.1.txt`。
- 新增本地工具 `scripts/generate_nas_spec_fixture.py`，仅接受 `toolchain.json` 中记录的 OpenAMSM snapshot SHA-256；table index、17 行数量和首尾 IE 名称均有固定校验。
- 本地测试通过 `CA_NAS_SPEC_SOURCE_DOCX` 提供外部 DOCX；临时 fixture 写入系统临时目录，脚本拒绝仓库内输出。
- 两项 table-backed tests 在无外部源的 CI 中显式 skip；最新 CI 共运行 83 项测试，81 项通过、2 项跳过；其余 schema/descriptor/bit/enum 测试照常执行。CI 不下载或缓存 3GPP 文档。
- `rights_status` 保持 `review-required`，不注册、不发布、不打 Tag。
- 历史边界：旧文件仍存在于之前公开提交 `f70d902` 及其后续祖先历史中；本轮不改写历史，因此不能声称已经撤回历史公开披露。
