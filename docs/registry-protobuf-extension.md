# CA Registry 的 Protobuf Schema 扩展提案

> **状态：设计提案（Proposal），未实现。**
> 本文只描述"把一个 Protobuf schema 包接纳为一等 Registry package"所需要的最小扩展，
> 不注册、不发布、不打 Tag、不修改任何 Registry schema 或 NAS 验证包。
> 本提案写作基线：`feat/nas-proto-schema-validation-20261210`，HEAD
> `f70d902fe2cdcd5e3ef06c1bdc8ff482f43d0e5f`（PR #39，Draft）。
> 权利状态：`rights_status: review-required`，**未批准**；本文不构成任何再分发授权。
> **引用约定：** 未特别标注的行号指写作时（2026-12-10）的仓库内容。写作期间
> `packages/ca/protocol/nas/v1/`、`.github/workflows/validate.yml`、`scripts/generate_nas_proto.py`、
> `tests/test_nas_proto_schema.py` 等文件正被并行修订；凡引用这些文件的行号均以
> `git show HEAD:<path>`（HEAD = `f70d902`）为准，复核时以 §8 的 grep 结果为准。
> `catalog/` 与 `contracts/` 在写作时未被并行修订改动。
>
> **整改后基线更新（2026-12-10）**：本提案写作后，PR #39 已完成第二轮复核整改，以下事实
> 已前进但**不改变**本提案的缺口分析（`catalog/`、`contracts/`、`validate_registry.py` 仍未修改）
> 与 MUST 结论：
> - `.proto` 的 `(nas_file).schema_version` 已升为 `1.1.0`（写作基线为 `1.0.0`）；
> - G2 的 protoc pin 已在 CI 落地：`.github/workflows/validate.yml` 新增 `nas-proto-schema`
>   job，按 win64/linux 资产 sha256 固定 protoc 37.0，并执行
>   `scripts/generate_nas_proto.py --check` 校验 generated Python/.pyi、descriptor 与
>   `conditional-rules.json`；GitHub Actions run `48530205903`（commit `a83c939`）已观察到该 job
>   成功，2026-12-11 复核整改后的 PR head `5ed5b24` 上 run `48706406912` 亦为 SUCCESS
>   （NAS gates：90 tests，88 passed + 2 项外部 DOCX 对拍 skip；registry：189 tests）；
> - `evidence/toolchain.json` 已补 linux 资产 sha256（架构不同哈希不同，不得复用 win64 哈希），
>   并分开记录 TS 24.501 官方档案日期与 OpenAMSM 内部快照日期；
> - NAS package 测试由 52 增至 78（NAS schema 模块；与 `tests/test_nas_spec_fixture.py`
>   合计 83，全仓 182）；规则注册表（55 条规则）已嵌入
>   `(nas_file).rules` 并随 descriptor 序列化，因此 `contract.proto.sources`/
>   `descriptor_set`/`generated` 的文件清单与哈希需按新 HEAD 重算；
> - 本文中所有 `f70d902` / `1.0.0` / `52 tests` 引用都是**写作基线**；当前分支以本段与 §8
>   的更新为准，注册时仍以当时提交的实际值为准。

---

## 0. 结论摘要

把 Protobuf schema 接纳为一等 Registry package，**不需要**新的 lock schema、新的 catalog
schema 版本或新的 Registry 版本号；需要的是**两个必需 schema 文件里的增量枚举/子块**（外加
`catalog.schema.yaml` 的 `family` 可选增量），加上 `validate_registry.py` 对
"非 YAML/非 UTF-8 文件"的**类型分派**，再加**一个包内的
`manifest.yaml` + `source.lock.yaml` + catalog 条目**。

| 阶段 | 内容 | 最小改动集合 |
| --- | --- | --- |
| **G1 注册**（让 Registry 接受该包，仍为 draft/candidate，不发布） | 枚举 + `contract.proto` 块 + validator 分派 + 包元数据 | `catalog/schema-package.schema.yaml`、`contracts/package-artifact-lock.schema.yaml`、`scripts/validate_registry.py`、新增包目录（`manifest.yaml`/`source.lock.yaml`）、`catalog/index.yaml` |
| **G2 验证**（使 descriptor/generated-code 漂移可被 CI 证明） | protoc 固定版本供给 + 漂移 gate | `tools`/`scripts` 生成检查脚本、`.github/workflows/validate.yml`、`evidence/toolchain.json`（per-platform 资产哈希） |
| **G3 发布**（GitHub Release，当前明确不做） | 消费包 builder + 权利批准 | `scripts/source_bundle.py`、`publication.license`、owner 权利决定、release tag |

**MUST（G1 阻塞项：3 个代码文件的 5 组改动 + 包内 3 件文件）：**

1. `catalog/schema-package.schema.yaml`：`contract.kind` 增加 `protobuf-schema`；
   `files[].document_kind` 增加 `protobuf-source` / `protobuf-descriptor-set` /
   `protobuf-generated-code`；`contract` 子块增加 `proto`（`contract` 是
   `additionalProperties: false`，不增加就会被 schema 拒绝）。
2. `contracts/package-artifact-lock.schema.yaml`：`package.kind` 增加 `protobuf-schema`
   （validator 要求 lock 的 `package.kind` 与 manifest 的 `contract.kind` 相等，
   见 `scripts/validate_registry.py` 第 208–210 行）。
3. `scripts/validate_registry.py`：把"对每个 `files[]` 无条件 `yaml.safe_load` +
   UTF-8 解码"改为**按 `document_kind` 分派**（第 140–169 行），否则 `.proto` / `.pb` /
   `_pb2.py` 一律被当成坏 YAML 拒绝（实测异常类型见 §1.3）。
4. 包内 `manifest.yaml` + `source.lock.yaml` + `catalog/index.yaml` 条目（这是"注册"本身）。

**SHOULD（不阻塞 G1，但影响语义清晰度或 G2/G3）：** `contract.serialization` 增加
`protobuf`、`catalog` 的 `family` 增加 `protocol-schema`、lock 增加受校验的 `protobuf`
子块、`.gitattributes` 的 `.pb binary` 规则泛化、`validation.required_profiles` 的
强制校验、protoc 的 CI 供给。

**OPTIONAL（可延后）：** 新增 `contracts/protobuf-*` lock schema、Go/Rust 等第二语言生成物、
portal 的 protobuf 筛选按钮、`validation.evidence` 的文件清单细化。

---

## 1. 现状与缺口

### 1.1 现有 Registry 的契约分类

`catalog/schema-package.schema.yaml` 是唯一能定义"一个 Registry package 长什么样"的契约
（`docs/package-format.md` 第 14 行），当前相关枚举如下（行号对应该文件）：

| 位置 | 字段 | 现有取值 | 对 protobuf 包的影响 |
| --- | --- | --- | --- |
| 第 41–49 行 | `contract.kind` | `openapi`、`openapi-bundle`、`json-schema`、`codec-contract`、`schema-set`、`owner-contract-bundle`、`capability-inventory` | **硬阻塞**：没有 Protobuf 分类 |
| 第 50–51 行 | `contract.serialization` | `yaml`、`json`、`mixed` | 软阻塞：没有 `protobuf`（可用 `mixed` 绕过） |
| 第 58–65 行 | `contract.specifications[]` | `{id, version}` | 可复用：记录 TS 24.501 V19.6.2 等规范坐标，**无需改 schema** |
| 第 74–75 行 | `files[].document_kind` | `openapi`、`schema-object`、`json-schema`、`codec-contract`、`yaml-data`、`json-data` | **硬阻塞**：没有 `.proto`、descriptor set、生成代码的文件类型 |
| 第 85–86 行 | `source.status` | `ca-authored`、`owner-supplied`、`upstream-pinned`、`derived`、`provenance-recorded`、`rights-review-required` | **不阻塞**：`derived` / `ca-authored` 已可表达本包的来源类别 |
| 第 99–100 行 | `publication.rights_status` | `approved`、`review-required`、`blocked`、`not-applicable` | **不阻塞**：`review-required` 已存在，正是本包应停留的状态 |
| 第 108、112–114 行 | `validation.required_profiles` | `array<string>`，**无 enum** | **不阻塞**：可直接写新 profile 名，但今天没有任何代码校验它（见 §1.3） |
| 第 38 行 | `contract.additionalProperties: false` | — | **硬阻塞**：不新增 `proto` 属性，manifest 带 `proto` 块会被拒绝 |
| 第 70 行 | `files[].additionalProperties: false` | — | 约束：`files[]` 项只能有 `path/document_kind/sha256/specification` 四个字段 |

同时 `catalog/catalog.schema.yaml` 的 `family`（第 25–26 行）只有
`3gpp-original`、`ca-derived`、`openamsm-owner`、`ca-capability-inventory`、`codec`、`other`，
**没有 protocol/protobuf 家族**；但 `family` 不在该 schema 的 `required` 列表（第 19 行）里，
因此 `family: other` 是零改动可用的兜底。

### 1.2 lock 侧的分类

现有锁模型有两套，用途不同：

- `contracts/source-bundle-lock.schema.yaml`（OpenAPI Source Bundle v1）**不可复用**：
  它把 OpenAPI 语义写死在自己的 enum 和结构里——`bundle.kind` 只接受
  `upstream-pinned` / `ca-maintained-derived` / `ca-authored`（第 50–56 行），
  `bundle.openapi_version` 要求 `^3\.0\.`（第 74–77 行），`selections` 必须正好是
  create/modify/release 三个生命周期操作（第 375–377 行的 `minItems/maxItems: 3` 与
  第 391–403 行的 `id`/`lifecycle` enum），`overlay` 是 OAS `$ref` overlay（第 230–328 行）。
- `contracts/package-artifact-lock.schema.yaml`（Package Artifact Lock v1）才是可作为
  Protobuf 包身份锁的基础：
  - `package.kind` enum 只有 `owner-contract-bundle`、`capability-inventory`、
    `codec-contract`、`schema-set`（第 20–21 行）→ **需要增加 `protobuf-schema`**；
  - `source.kind` enum 已有 `ca-authored` / `owner-supplied` / `upstream-pinned` /
    `derived`（第 27–28 行）→ **无需改动**；
  - `files[]` 必填 `path`、`byte_length`、`git_blob_sha1`（第 49–62 行），对二进制
    descriptor set、`.py`/`.pyi`、`.proto` 都是合适的身份三元组；
  - `metadata` 是 `additionalProperties: true`（第 63–65 行）→ 在**最小方案**里可以把
    protoc/schema_version 之类的生成溯源放在这里而无需改 lock schema。

### 1.3 `validate_registry.py` 的硬编码与可切换点

`scripts/validate_registry.py` 是 CI 与本地唯一的 Registry 校验入口。逐段核对后，与
Protobuf 包直接相关的行为如下：

| 行号 | 行为 | 对 protobuf 包的含义 |
| --- | --- | --- |
| 第 100 行 | `rglob("manifest.yaml")`，只扫描有 manifest 的目录 | 为什么未注册的 `packages/ca/protocol/nas/v1/` 今天不会破坏 CI——它没有 manifest |
| 第 104–110 行 | 用 `catalog/schema-package.schema.yaml` 校验每个 manifest | 上一节所有 enum 在这里变成硬失败 |
| 第 118–121 行 | 只有 `openapi` / `openapi-bundle` 强制 `contract.openapi_versions` | 对 protobuf 包不适用，也无需改 |
| 第 124–136 行 | 每个 `files[]` 路径必须是包内相对路径、必须存在、不得重复 | 生成代码/descriptor 放入 `files[]` 后自动受此保护 |
| 第 137–139 行 | 若声明 `sha256` 则逐字节校验（未声明则跳过） | 字节身份真正的强制点是 lock（第 222–228 行），`sha256` 属 SHOULD |
| **第 140–143 行** | **对每个 `files[]` 无条件 `yaml.safe_load(raw.decode("utf-8"))`** | **硬阻塞**：`.proto`、`_pb2.py`、`.pyi`、`.pb` 全部被当成坏 YAML |
| 第 144–169 行 | 按 `document_kind` 做内容校验（`json-data` 要求合法 JSON、`json-schema` 要求 Draft 2020-12、`openapi` 校验 OAS 版本/文档） | 新增 kind 必须在这里有明确分支，否则要么漏检、要么误判 |
| 第 171–194 行 | 读取 `source.lock_file`；未显式给 `lock_schema` 时，`openapi-bundle` 用 source-bundle-lock，其它 kind 用 package-artifact-lock | `protobuf-schema` 会自动落到 package-artifact-lock，所以只需扩它的 enum |
| 第 203–211 行 | 非 OpenAPI bundle 时要求 `lock.package.kind == manifest.contract.kind` | manifest/lock 两侧的 `protobuf-schema` 必须同时存在 |
| 第 213–221 行 | lock 的 `package.id/version` 必须等于 manifest；**lock 文件集合必须与 manifest `files[]` 完全相等** | 生成代码与 descriptor 若要在 lock 里受保护，就**必须**同时出现在 `files[]`（不能只锁不声明） |
| 第 222–228 行 | 逐文件校验 `byte_length` 与 Git blob SHA-1 | 任何手工改动/换行转换都会失败——这是不可变性的执行点 |
| 第 255–256 行 | 只有 `openapi-bundle` / `owner-contract-bundle` / `capability-inventory` 被列为"必须有 Source Lock" | 由于 schema 已强制 `source.lock_file`（第 83 行），这项实际是防御性冗余；新增 kind 可加可不加 |
| 第 264–276 行 | `release_enabled: true` 时强制 `status: released`、`rights_status: approved`、`validation.status: passed`、`release.status: released`、license 非空 | 权利门的执行点；proposal 阶段不触发 |
| 第 320–414 行 | Capability Inventory 的 `standardRef` 唯一性/文档一致性 gate | 非 inventory 包只有在 payload 出现 `standardRef` 且带 `metadata` 时才会被误伤（第 350–361 行）；protobuf 包的规则引用字段不应叫 `standardRef` |
| 第 509–519 行 | PASS 汇总行只提 "Source Bundle Locks" 等 | 建议实现时把 protobuf 包数量/锁类型纳入汇总（OPTIONAL） |

**实测（2026-12-10，本仓库 Python 3.14 环境）：** 用与第 140–143 行相同的
`yaml.safe_load(raw.decode("utf-8"))` 读取候选包文件，结果如下——这不是推断，是复现：

| 文件 | UTF-8 解码 | YAML 解析结果 |
| --- | --- | --- |
| `packages/ca/protocol/nas/v1/nas_options.proto` | 成功 | `yaml.scanner.ScannerError` |
| `packages/ca/protocol/nas/v1/generated/python/nas_options_pb2.py` | 成功 | `yaml.parser.ParserError` |
| `packages/ca/protocol/nas/v1/generated/python/nas_options_pb2.pyi` | 成功 | `yaml.scanner.ScannerError` |
| `packages/ca/protocol/nas/v1/evidence/nas_schema.descriptor.pb` | **失败** | `UnicodeDecodeError` |

因此：**只要 `files[]` 里出现上述任一文件，今天的 Registry 校验就会 `ERROR:` 退出**。
如果不把 descriptor/生成代码放进 `files[]`，它们就无法进入 lock（第 217–221 行要求集合相等），
descriptor 漂移就只剩包内测试可证、Registry 层不可证——这不是"一等 package"。

### 1.4 打包与 CI 侧

- `scripts/source_bundle.py` 第 10–17 行的 `SUPPORTED_KINDS` 不含 Protobuf kind，
  第 37–39 行对未知 kind 直接 `raise`，所以**发布路径**（`package_release.py` 第 53 行调用它）
  在 G1 阶段还不需要、在 G3 阶段必须扩展。
- `scripts/package_release.py` 第 22–31 行按 manifest 的 `release.tag` 唯一定位包，第 37–46 行
  执行五项发布拒绝条件（status/rights/validation/license/files）——这些是通用逻辑，**无需**
  为 protobuf 改动。
- `.github/workflows/validate.yml` 第 22–32 行只安装 `requirements.txt` 依赖、跑单元测试和
  `validate_registry.py`，**不安装 protoc**；在基线 HEAD 上
  `git show HEAD:.github/workflows/validate.yml | grep -c protoc` 为 `0`。因此今天
  descriptor/生成代码的字节级漂移 gate 只在维护者本地可执行
  （`packages/ca/protocol/nas/v1/README.md` 的 Known limitations 第 9 条也这么写）。
  **写作期间工作树已出现 protoc 供给相关的修订**，说明 G2 的工作正在并行推进；本提案
  不依赖该修订的完成状态。
- `.gitattributes` 第 2 行把 `packages/**` 全当文本（`text eol=lf`），第 5 行仅对
  `packages/ca/protocol/nas/v1/**/*.pb` 声明 `binary`。**包一旦迁移到正式路径，这条
  binary 规则就失效**，`.pb` 会被当成文本参与换行归一化，Git blob 身份随之改变。

### 1.5 文档层面的矛盾

扩展必须同时修订五处会与 Protobuf package 直接冲突的表述，否则 Registry 会自相矛盾：

| 文件 | 位置 | 现状 | 需要的表述 |
| --- | --- | --- | --- |
| `docs/package-format.md` | 第 5–12 行 | 目录布局只有 `manifest.yaml`/`source.lock.yaml`/`standard/`/`tests/` | 增加 `proto/`、`generated/`、`evidence/`、`rules/` 的正式布局 |
| `docs/package-format.md` | 第 22–27 行 | 只描述 `contract.kind: openapi-bundle` 的消费 ZIP | 增加 protobuf-schema 的消费 ZIP 内容 |
| `docs/architecture.md` | 第 26–31 行 | "YAML is the canonical authoring and storage format" | 改为"YAML 是 YAML/OpenAPI/JSON Schema 家族的规范存储格式；一个 `protobuf-schema` 包的规范源是 `.proto`，生成器唯一输入是 protoc descriptor set" |
| `docs/validation-and-release.md` | 第 3–13、15–19、29–33 行 | 七层验证与 Release 门只举 OpenAPI 例子 | 增列 protobuf 的三条 profile（compile / descriptor drift / generated-code drift） |
| `docs/versioning-and-provenance.md` | 第 5–12 行 | 版本维度表无 protoc pin / schema_version | 增加两行，并说明互不替代 |

### 1.6 候选包当前状态（未注册）

- 位置：`packages/ca/protocol/nas/v1/`（4 个 `.proto`、8 个生成文件
  `generated/python/*_pb2.py|pyi`、`evidence/nas_schema.descriptor.pb`、3 个机器可读 JSON
  `conditional-rules.json`/`ie-inventory.json`/`free5gc-mapping.json`、docs/evidence）。
- **没有** `manifest.yaml`、**没有** `source.lock.yaml`、**不在** `catalog/index.yaml`；
  `packages/ca/protocol/nas/v1/README.md` 第 222–234 行与
  `docs/nas-proto-schema-validation-20261210.md` 第 44–51 行明确记录这是"技术验证分支的
  临时布局、故意未注册"。
- 目录布局本身也不符合 `docs/package-format.md` 的 `packages/<namespace>/<domain>/<package-name>/`
  约定（`packages/ca/protocol/nas/v1/` 多了一层版本目录）——注册时应迁移，而不是原地转正。
- 权利：README 第 195–210 行、`docs/nas-proto-schema-validation-20261210.md` 第 37–42 行
  写明 `rights_status: review-required`，在 owner 记录决定前不得注册/发布/再分发。
- 当前 Registry 基线（实测 `python scripts/validate_registry.py`，2026-12-10）：
  `PASS: 5 package manifest(s), 3 capability inventory payload(s), ...`，两个可选 gate 报
  `NOT_RUN`；即本提案的扩展不得改变这 5 个包的结果。

### 1.7 缺口小结

| # | 缺口 | 精确位置 | 后果 | 必要性 |
| --- | --- | --- | --- | --- |
| B1 | 无 protobuf `contract.kind` | `catalog/schema-package.schema.yaml` 第 41–49 行 | manifest 无法通过 schema | MUST（G1） |
| B2 | 无 protobuf `document_kind` | 同上 第 74–75 行 | `.proto`/`.pb`/生成代码无法声明 | MUST（G1） |
| B3 | `contract` 无 `proto` 子块 | 同上 第 38 行（`additionalProperties: false`） | protoc pin/生成物清单无处安放 | MUST（G1） |
| B4 | lock 无 protobuf `package.kind` | `contracts/package-artifact-lock.schema.yaml` 第 20–21 行 | lock 校验失败（第 208–210 行） | MUST（G1） |
| B5 | 无条件 YAML/UTF-8 解析 | `scripts/validate_registry.py` 第 140–143 行 | 二进制/非 YAML 文件即失败 | MUST（G1） |
| B6 | 无 protoc 供给与漂移 CI | `.github/workflows/validate.yml` 全文 | descriptor/生成代码漂移不可由 CI 证明 | MUST（G2）/SHOULD（G1） |
| B7 | 发布 builder 无该 kind | `scripts/source_bundle.py` 第 10–17 行 | 无法产出消费 ZIP | MUST（G3） |
| B8 | `.pb binary` 规则绑定旧路径 | `.gitattributes` 第 5 行 | 迁移后 Git blob 身份被换行破坏 | SHOULD（G1） |
| B9 | `required_profiles` 无强制力 | `scripts/validate_registry.py`（全文无引用） | profile 列表可随便写而不被测 | SHOULD（G2） |

---

## 2. 最小扩展方案

### 2.1 设计原则

1. **只做增量（additive）**：只新增 enum 取值、可选属性、校验分支；不改变任何既有取值的语义，
   5 个已注册包与 `schema_package_version: 1` 保持不变（manifest 是 Registry 私有元数据，
   不进消费 ZIP，因此旧校验器读新 manifest 的兼容性只需内部一致即可）。
2. **字节身份单一事实源**：manifest `files[]` 负责"声明 + SHA-256"，lock `files[]` 负责
   "byte_length + Git blob SHA-1"；两者集合必须相等（现有校验第 217–221 行）。
   `contract.proto` 只声明**生成契约**（protoc pin、角色、语言），不替代 lock。
3. **descriptor 是唯一生成器输入**：与验证包既有设计一致（`packages/ca/protocol/nas/v1/docs/design.md`
   第 7–15、161–180 行），不引入独立 CA Protocol IR、不建第二套 NAS IE 定义。
4. **不新增 lock schema**：优先复用 `package-artifact-lock.schema.yaml` v1（理由见 §2.4）。
5. **验证 profile 显式化**：`validation.required_profiles` 是自由字符串数组，新增 profile 名
   不需要 schema 改动；但实现时必须让 CI 真的执行这些 profile，否则 profile 只是自证。

### 2.2 枚举扩展（精确 diff）

**(a) `catalog/schema-package.schema.yaml`：`contract.kind`（MUST，第 41–49 行）**

```yaml
      kind:
        enum:
          - openapi
          - openapi-bundle
          - json-schema
          - codec-contract
          - schema-set
          - owner-contract-bundle
          - capability-inventory
          - protobuf-schema          # 新增
```

为什么必须是新 kind、而不是复用 `schema-set` 或 `codec-contract`：

- `schema-set` 的既有语义是"JSON/YAML Schema 集合"（`ca.shared.artifact-slots` 是 Draft
  2020-12 JSON Schema + conformance JSON），没有 protoc pin、没有 descriptor set，
  `scripts/source_bundle.py` 会把它当普通文件集打包；复用会隐藏"生成代码/descriptor 也是
  受锁的构建产物"这一事实。
- `codec-contract` 是 Provider 解码结果的**输出契约**（`ca.codec.nas-5gsm.release-request-read`
  的语义），不是协议结构的权威 schema；复用会把两种完全不同的验证 profile
  （conformance vs compile/drift）混在一个 kind 下。
- 新 kind 让 validator/CI/builder 能按 kind 精确分派，且不改变任何既有包的行为——这是
  最小且可审查的切口。

**(b) `catalog/schema-package.schema.yaml`：`files[].document_kind`（MUST，第 74–75 行）**

```yaml
        document_kind:
          enum:
            - openapi
            - schema-object
            - json-schema
            - codec-contract
            - yaml-data
            - json-data
            - protobuf-source          # 新增：.proto 源
            - protobuf-descriptor-set  # 新增：FileDescriptorSet 二进制
            - protobuf-generated-code  # 新增：protoc 生成的 .py/.pyi（将来其余语言同属此 kind）
```

拆成三个取值而不是一个 `protobuf`，是因为三者需要的校验行为不同：`protobuf-source` 需要
（可选的）protoc 编译校验；`protobuf-descriptor-set` 必须按二进制处理、并可用
`FileDescriptorSet.ParseFromString` 做结构校验；`protobuf-generated-code` 需要按文本处理、
按锁做字节校验、并可选做 pyright/import 校验。三者共用 `json-data` 会丢失这些分派点。

注意：`conditional-rules.json`、`ie-inventory.json`、`free5gc-mapping.json` 继续用既有
`json-data`（第 144–148 行的 JSON 语法校验直接适用），**不需要**为它们新增 kind。

**(c) `contract.serialization`（SHOULD，第 50–51 行）**

```yaml
      serialization:
        enum: [yaml, json, mixed, protobuf]   # 新增 protobuf
```

一个 protobuf package 的 `files[]` 同时含 `.proto`、二进制 descriptor、生成代码与 JSON
证据，严格说不是单一序列化；推荐 `serialization: protobuf` 表示"权威 schema 的序列化族是
protobuf"，若评审希望零枚举改动，可用 `mixed` 兜底——两种选择都不影响 G1 的其它部分。

**(d) `contract` 增加 `proto` 子块（MUST，因第 38 行 `additionalProperties: false`）**

```yaml
  contract:
    type: object
    additionalProperties: false
    required: [kind, serialization]
    properties:
      kind: {}                       # 见 (a)，此处省略展开
      serialization: {}              # 见 (c)，此处省略展开
      proto:
        type: object
        additionalProperties: false
        required: [syntax, protoc, sources, descriptor_set, generated]
        properties:
          syntax:
            const: proto3            # 本包是 proto3；将来若需 proto2 再放宽为 enum
          schema_version:            # SHOULD：与 FileOptions (nas_file).schema_version 对应
            type: string
            pattern: '^[0-9]+\.[0-9]+\.[0-9]+$'
          protoc:
            type: object
            additionalProperties: false
            required: [version]
            properties:
              version: {type: string, minLength: 1}       # 例如 "37.0"
              version_output: {type: string}             # 例如 "libprotoc 37.0"
              assets:                                    # SHOULD：CI 供给用的官方资产
                type: array
                minItems: 1
                items:
                  type: object
                  additionalProperties: false
                  required: [name, sha256]
                  properties:
                    name: {type: string, minLength: 1}    # 例如 protoc-37.0-linux-x86_64.zip
                    sha256:
                      type: string
                      pattern: '^[a-f0-9]{64}$'
          sources:                    # MUST：参与编译的 .proto 全集
            type: array
            minItems: 1
            uniqueItems: true
            items:
              type: object
              additionalProperties: false
              required: [path]
              properties:
                path: {type: string, minLength: 1}
                sha256:
                  type: string
                  pattern: '^[a-f0-9]{64}$'
          descriptor_set:
            type: object
            additionalProperties: false
            required: [path, format]
            properties:
              path: {type: string, minLength: 1}
              format: {const: FileDescriptorSet}
              include_imports: {type: boolean}
              sha256:
                type: string
                pattern: '^[a-f0-9]{64}$'
          generated:
            type: array
            minItems: 1
            items:
              type: object
              additionalProperties: false
              required: [path, language]
              properties:
                path: {type: string, minLength: 1}
                language: {enum: [python, go, cpp, java, rust]}
                runtime: {type: string}                  # 例如 "protobuf==7.37.0"
                generator_flags:
                  type: array
                  items: {type: string}
                sha256:
                  type: string
                  pattern: '^[a-f0-9]{64}$'
```

**字段必要性与最小裁剪：**

| 字段 | 必要性 | 理由 | 最小裁剪 |
| --- | --- | --- | --- |
| `proto.syntax` | MUST | 声明 proto3；proto2/proto3 的 presence/枚举语义不同 | 固定 `const: proto3` |
| `proto.protoc.version` | MUST | 生成器身份；protoc 升级必然改变生成代码/descriptor 字节 | 不可裁 |
| `proto.protoc.version_output` | SHOULD | 让 `protoc --version` 可机读比对，防"声称 37.0 实为别的版本" | 可并入 `version` |
| `proto.protoc.assets[]` | SHOULD（G2 变 MUST） | CI 必须以校验和验证下载的 protoc；Windows 与 Linux 资产哈希**不同** | 暂存于 `evidence/toolchain.json` |
| `proto.sources[]` | MUST | 编译输入全集；决定"哪些 .proto 必须出现在 files[]" | 只列 path，SHA 由 files[] 承担 |
| `proto.descriptor_set` | MUST | 生成器的唯一输入；漂移 gate 的基准 | `format` 必需，`sha256` 可由 files[] 承担 |
| `proto.generated[]` | MUST | 锁覆盖哪些生成物、用什么语言/运行时 | 只列 path+language，SHA 由 files[] 承担 |
| `proto.schema_version` | SHOULD | 与 FileOptions `schema_version` 对齐；登记时冻结 ABI 的显式声明 | 可省略（版本语义退回 §4） |
| `generator_flags` | OPTIONAL | 复现 protoc 命令（`--descriptor_set_out --include_imports --python_out --pyi_out`） | 可省略（命令记录在 toolchain evidence） |

> 说明：`proto` 块里的 `sha256` 与 `files[].sha256` 重复。推荐保留（manifest 自描述、
> 便于 grep 复核），但**实现时 validator 必须断言同路径两处相等**；若评审认为重复不可接受，
> 最小裁剪是 `proto` 块只保留 path，全部 SHA-256 只写 `files[]`。两种都满足"锁覆盖字节"。

**(e) `contracts/package-artifact-lock.schema.yaml`：`package.kind`（MUST，第 20–21 行）**

```yaml
      kind:
        enum: [owner-contract-bundle, capability-inventory, codec-contract, schema-set, protobuf-schema]
```

**(f) `catalog/catalog.schema.yaml`：`family`（SHOULD，第 25–26 行）**

```yaml
        family:
          enum: [3gpp-original, ca-derived, openamsm-owner, ca-capability-inventory, codec, other, protocol-schema]
```

`family` 非必填，`other` 可零改动兜底；新增 `protocol-schema` 只是为了让 portal/矩阵能把
"协议结构 schema"与"其它"分开，不阻塞 G1。

### 2.3 validator 的最小改动（MUST）

核心是把第 140–169 行改成"先按 kind 分派，再决定怎么读内容"。语义草案：

```python
# 第 140 行附近的替换逻辑（示意，非最终代码）
raw = candidate.read_bytes()
if item["document_kind"] in ("protobuf-source", "protobuf-generated-code"):
    pass                                # 只做字节级校验（sha256 已在第 137-139 行）
elif item["document_kind"] == "protobuf-descriptor-set":
    # 可选：descriptor_pb2.FileDescriptorSet().ParseFromString(raw)
    pass
else:
    text = raw.decode("utf-8")          # 既有分支保持原语义
    document = yaml.safe_load(text)
    ...                                  # 既有 json-data / json-schema / openapi 分支
```

补充要求：

1. **不得**为了绕过解析错误而在 manifest 里只声明 JSON 文件、把 descriptor/生成代码留在
   `files[]` 之外——第 217–221 行要求 lock 与 manifest 文件集合相等，那样 descriptor 就
   不在锁里，直接违背"漂移可检测"。
2. 建议新增 kind→required profile 的强制校验（SHOULD，见 §2.5）：`protobuf-schema` 的
   `validation.required_profiles` 必须包含 §5.2 的核心 profile 集合，否则 `fail`。
3. 第 255–256 行可加入 `protobuf-schema` 作为防御性冗余（OPTIONAL）：schema 已强制
   `source.lock_file`（第 83 行），所以它不是 G1 的阻塞项，但写上去更一致。
4. 第 230–253 行的 OpenAPI 专属分支必须保持"只对 `openapi-bundle` 生效"，不能被新 kind
   误闯入；由于 `is_openapi_bundle` 是显式比较（第 203 行），现状天然满足，只需在新增
   kind 的分支里不要复用 OpenAPI 检查。

### 2.4 lock 方案：复用 v1，不新增 protobuf 专用 lock

**推荐：复用 `contracts/package-artifact-lock.schema.yaml` v1 + 新 kind。** 理由：

- lock 的职责是**字节身份 + 包身份 + 来源类别**；这三件事对 `.proto`/`.pb`/`.py` 与对
  JSON/YAML 没有区别，`files[]` 的 `byte_length` + `git_blob_sha1` 已经足够。
- protobuf 特有的信息是**生成契约**（protoc 版本、编译输入、生成物语言），它属于
  manifest 的 `contract.proto`，不属于字节锁；硬塞进 lock 会造成同一事实两处维护。
- 新增 lock schema 会引入第二个校验分支、第二个版本号（`lock_version`）和第二个
  "锁格式"概念，违反最小扩展目标。

**可选的两级增强（不阻塞 G1）：**

- OPTIONAL：lock 增加顶层可选 `protobuf` 块（`additionalProperties: false` 的锁顶层需追加
  一个属性），受 schema 校验，内容为 `protoc.version`、`descriptor_set.path`、
  `schema_version`、`generated[].language`。
- 最小兜底：这些信息写进 lock 既有 `metadata`（第 63–65 行 `additionalProperties: true`），
  零 schema 改动，但不受 schema 校验、只供人读。

**何时才值得新 schema（OPTIONAL，本轮明确不做）：** 当需要把 descriptor set 的语义断言
（message/field/IEI 覆盖、字段号 golden diff、规则清单一致性）也变成 schema 可校验的结构时，
再考虑独立 `contracts/protobuf-descriptor-lock.schema.yaml`；在那之前，这些断言由包内测试
（`tests/test_nas_proto_schema.py`）与 CI gate 承担更合适。

### 2.5 打包、CI 与文件属性的扩展（SHOULD → G2/G3 的 MUST）

1. `scripts/source_bundle.py` `SUPPORTED_KINDS`（第 10–17 行）增加 `protobuf-schema`：
   G1 不需要（不发布），**G3 必须**；否则 `package_release.py` 会在 builder 处 raise。
2. `scripts/generate_nas_proto.py`（HEAD 第 36–47 行硬编码 `PACKAGE`/`PROTO_FILES`/
   `GENERATED_FILES`/`DESCRIPTOR`）在正式注册后应改为**由 manifest 的 `contract.proto` 驱动**
   （`--package-id` 参数），或由新的 `scripts/validate_protobuf_package.py` 读取 manifest
   执行同一逻辑。理由：一等 kind 不能绑定一个包的硬编码路径；但若只服务本包，
   更新常量即可（最小裁剪），代价是第二个 protobuf 包还要再改脚本。
3. `.github/workflows/validate.yml` 增加 protobuf job（形态见 §5.3）；protoc 供给必须
   **校验和验证 + 失败即失败**，不允许静默跳过。仓库现有"未测量就报 NOT_RUN、供给了却
   仍 NOT_RUN 即失败"的诚实模式（`docs/ci-gate-provisioning.md` 第 31–46 行）应被沿用。
4. `.gitattributes`：把第 5 行从绑定 `packages/ca/protocol/nas/v1/**` 改为
   `packages/**/*.pb binary`（或按正式路径另加一条），保证迁移后 descriptor 不被换行归一化；
   `.proto`/`.py`/`.pyi` 继续按文本（`eol=lf`）管理。
5. `evidence/toolchain.json`：当前只记录 `protoc-37.0-win64.zip` 的 sha256（第 3–10 行），
   CI 跑 Linux，必须补充 `protoc-37.0-linux-x86_64.zip` 的 sha256（或改用固定容器 digest）。
   **不得**把 Windows 资产哈希复用到 Linux 资产。

### 2.6 最小切分矩阵（MUST / SHOULD / OPTIONAL）

| 改动 | 必要性 | G1 | G2 | G3 | 备注 |
| --- | --- | --- | --- | --- | --- |
| `contract.kind: protobuf-schema` | MUST | ✓ | | | 分类入口 |
| `contract.proto` 块 | MUST | ✓ | | | 生成契约的唯一位置 |
| `files[].document_kind` 三新值 | MUST | ✓ | | | 允许声明 proto/descriptor/生成物 |
| lock `package.kind: protobuf-schema` | MUST | ✓ | | | manifest/lock 一致性 |
| validator 按 kind 分派（第 140–169 行） | MUST | ✓ | | | 否则文件即失败 |
| `manifest.yaml` + `source.lock.yaml` + catalog 条目 | MUST | ✓ | | | 注册本身 |
| `.gitattributes` 泛化 `.pb` | SHOULD | ✓ | | | 迁移后 blob 身份正确 |
| `serialization: protobuf` | SHOULD | ✓ | | | 可用 `mixed` 兜底 |
| `catalog.family: protocol-schema` | SHOULD | ✓ | | | 可用 `other` 兜底 |
| `required_profiles` 强制校验 | SHOULD | | ✓ | | 否则 profile 可自证 |
| protoc CI 供给 + drift job | SHOULD（G1 起）/ MUST（G2） | | ✓ | | 漂移证明 |
| `generate_nas_proto.py` manifest 驱动/通用校验脚本 | SHOULD | | ✓ | | 可维护性 |
| `source_bundle.py` 支持新 kind | MUST（G3） | | | ✓ | 消费 ZIP |
| lock 顶层 `protobuf` 块 / 新 lock schema | OPTIONAL | | | | metadata 兜底即可 |
| portal 的 protobuf 筛选 | OPTIONAL | | | | 现有 portal 已能显示任意 kind |

---

## 3. manifest / catalog / lock / generated artifacts 的正式组织方式

### 3.1 目标目录布局

正式注册时**不要**原地转正 `packages/ca/protocol/nas/v1/`（它多了一层版本目录，不符合
`docs/package-format.md` 第 5 行的 `packages/<namespace>/<domain>/<package-name>/`）。建议：

```text
packages/ca/protocol/nas-5gsm-modification-request/     # <namespace>/<domain>/<package-name>
  manifest.yaml                     # Registry 元数据（不进消费 ZIP）
  source.lock.yaml                  # Package Artifact Lock v1（进消费 ZIP）
  proto/                            # 规范源：4 个 .proto
    nas_options.proto
    nas_5gsm_common.proto
    nas_5gsm_ies.proto
    nas_5gsm.proto
  generated/python/                 # protoc 37.0 生成物（提交，受锁）
    nas_options_pb2.py  nas_options_pb2.pyi
    nas_5gsm_common_pb2.py  nas_5gsm_common_pb2.pyi
    nas_5gsm_ies_pb2.py  nas_5gsm_ies_pb2.pyi
    nas_5gsm_pb2.py  nas_5gsm_pb2.pyi
  evidence/
    nas_schema.descriptor.pb        # FileDescriptorSet（--include_imports）
    toolchain.json                  # protoc/protobuf runtime/规范 pin
    conformance.json                # nas_binary_encoding: NOT_IMPLEMENTED 的诚实声明
    pyright-report.json             # 类型检查证据（本地 gate）
    spec-bit-expectations.json      # CA 维护的规范派生期望（CI 对拍）
    commands.md                     # 命令与证据（含本地-only DOCX 对拍记录）
  # 注：整表 fixture 已按 Rights 方案 B 从当前树删除；不进入未来包布局。
  rules/                            # 机器可读的规则/清单元数据（JSON）
    conditional-rules.json
    ie-inventory.json
    free5gc-mapping.json
  docs/                             # 人读设计/证据（Registry 元数据，不进消费 ZIP）
    ie-inventory.md
    design.md
    free5gc-mapping.md
  examples/                         # 手写示例（验证证据，不进 files[]）
    pdu_session_modification_request_example.py
  pyrightconfig.json
```

**包/目录标识建议：**

| 字段 | 值 | 约束来源 |
| --- | --- | --- |
| `package.id` | `ca.protocol.nas-5gsm.modification-request` | `catalog/schema-package.schema.yaml` 第 25 行 pattern |
| `package.namespace` | `ca.protocol` | 第 27 行 `minLength: 1` |
| `package.domain` | `nas.n1-5gsm` | 第 28 行 `minLength: 1` |
| `package.name` | `CA NAS 5GSM PDU Session Modification Request ProtoBuf schema` | 第 26 行 |
| `package.version` | `0.1.0`（首次注册） | 第 29–31 行 SemVer |
| `package.status` | `draft`（注册时）→ `candidate`（G2 全绿）→ `released`（G3 权利批准后） | 第 32–33 行 |
| `contract.kind` | `protobuf-schema` | **新增** |

> `package.status: draft` 是对"Registry stays Draft"的直接体现：schema 允许 `draft`
> （第 33 行），而现有 5 个包都是 `candidate`（`catalog/index.yaml` 第 9、17、25、33、41 行）。
> 如果评审希望与既有包保持一致，也可首次即 `candidate`；但 `release_enabled` 必须为 false、
> `rights_status` 必须为 `review-required`，不得因 `candidate` 而暗示可发布。

### 3.2 `manifest.yaml` 示例（示意，未提交）

```yaml
schema_package_version: 1
package:
  id: ca.protocol.nas-5gsm.modification-request
  name: CA NAS 5GSM PDU Session Modification Request ProtoBuf schema
  namespace: ca.protocol
  domain: nas.n1-5gsm
  version: 0.1.0
  status: draft
  maintainer: ConnectionAgent
  summary: >-
    ProtoBuf schema for the 3GPP TS 24.501 V19.6.2 PDU SESSION MODIFICATION REQUEST
    (table 8.3.7.1.1): structure in messages/fields, NAS wire metadata in custom
    options, protoc FileDescriptorSet as the only generator input. Non-executable;
    no NAS binary codec is implemented.
contract:
  kind: protobuf-schema
  serialization: protobuf
  specifications:
    - {id: "3GPP TS 24.501", version: "V19.6.2"}
    - {id: "3GPP TS 24.007", version: "V19.5.0"}
    - {id: "3GPP TS 24.008", version: "V19.5.0"}
  proto:
    syntax: proto3
    schema_version: "1.1.0"
    protoc:
      version: "37.0"
      version_output: "libprotoc 37.0"
      assets:
        - {name: protoc-37.0-win64.zip, sha256: "<toolchain.json 现有值>"}
        - {name: protoc-37.0-linux-x86_64.zip, sha256: "<G2 时补录>"}
    sources:
      - {path: proto/nas_options.proto,       sha256: "<64 hex>"}
      - {path: proto/nas_5gsm_common.proto,   sha256: "<64 hex>"}
      - {path: proto/nas_5gsm_ies.proto,     sha256: "<64 hex>"}
      - {path: proto/nas_5gsm.proto,         sha256: "<64 hex>"}
    descriptor_set:
      path: evidence/nas_schema.descriptor.pb
      format: FileDescriptorSet
      include_imports: true
      sha256: "<64 hex>"
    generated:
      - {path: generated/python/nas_options_pb2.py,     language: python, runtime: "protobuf==7.37.0"}
      - {path: generated/python/nas_options_pb2.pyi,   language: python, runtime: "protobuf==7.37.0"}
      - {path: generated/python/nas_5gsm_common_pb2.py, language: python, runtime: "protobuf==7.37.0"}
      - {path: generated/python/nas_5gsm_common_pb2.pyi, language: python, runtime: "protobuf==7.37.0"}
      - {path: generated/python/nas_5gsm_ies_pb2.py,   language: python, runtime: "protobuf==7.37.0"}
      - {path: generated/python/nas_5gsm_ies_pb2.pyi, language: python, runtime: "protobuf==7.37.0"}
      - {path: generated/python/nas_5gsm_pb2.py,       language: python, runtime: "protobuf==7.37.0"}
      - {path: generated/python/nas_5gsm_pb2.pyi,     language: python, runtime: "protobuf==7.37.0"}
files:
  - {path: proto/nas_options.proto, document_kind: protobuf-source, sha256: "<64 hex>", specification: "3GPP TS 24.007 V19.5.0 formats/IEI"}
  - {path: proto/nas_5gsm_common.proto, document_kind: protobuf-source, sha256: "<64 hex>"}
  - {path: proto/nas_5gsm_ies.proto, document_kind: protobuf-source, sha256: "<64 hex>", specification: "3GPP TS 24.501 V19.6.2 clause 9.11.4"}
  - {path: proto/nas_5gsm.proto, document_kind: protobuf-source, sha256: "<64 hex>", specification: "3GPP TS 24.501 V19.6.2 table 8.3.7.1.1"}
  - {path: evidence/nas_schema.descriptor.pb, document_kind: protobuf-descriptor-set, sha256: "<64 hex>"}
  # generated 8 项：document_kind: protobuf-generated-code，逐项 sha256
  - {path: generated/python/nas_5gsm_pb2.py, document_kind: protobuf-generated-code, sha256: "<64 hex>"}
  # ... 其余 7 个生成文件同理 ...
  - {path: rules/conditional-rules.json, document_kind: json-data, sha256: "<64 hex>"}
  - {path: rules/ie-inventory.json, document_kind: json-data, sha256: "<64 hex>"}
  - {path: rules/free5gc-mapping.json, document_kind: json-data, sha256: "<64 hex>"}
  - {path: evidence/toolchain.json, document_kind: json-data, sha256: "<64 hex>"}
source:
  status: derived
  lock_file: source.lock.yaml
  lock_schema: contracts/package-artifact-lock.schema.yaml
  notes: >-
    CA-authored ProtoBuf structure derived from the factual IE tables and clause
    references of 3GPP TS 24.501 V19.6.2; specification text is not reproduced.
    Source classification derived, not an official 3GPP export.
publication:
  audience: internal
  portal_visible: false
  release_enabled: false          # 权利未决 + 未发布
  rights_status: review-required  # owner 决定前保持不变
  notices:
    - THIRD_PARTY_NOTICES.md
validation:
  status: not-run                 # G2 的 profile 全部实测通过后才可改为 passed
  required_profiles:
    - package-artifact-lock-v1
    - protobuf-schema-proto3
    - protoc-pinned-37.0
    - protobuf-compile-pass
    - protobuf-descriptor-drift-zero
    - protobuf-generated-code-drift-zero
    - protobuf-evidence-fixture-agreement
    - runtime-non-executable
    - product-acceptance-not-run
  evidence:
    - evidence/toolchain.json
    - evidence/commands.md
    - evidence/pyright-report.json
release:
  tag: schema-ca-protocol-nas-5gsm-modification-request-v0.1.0
  status: not-released
```

说明：

- `files[]` 是**消费 payload** 的声明；`docs/`、`examples/`、`pyrightconfig.json` 不进
  `files[]`（与现有包"docs 不属消费 payload"的做法一致）。`evidence/toolchain.json` 建议进
  `files[]`，因为它是可机读的 protoc/规范 pin，消费者需要据此复现。
- `manifest.yaml` 与 `source.lock.yaml` **不进**消费 ZIP（`docs/package-format.md` 第 14 行、
  `docs/architecture.md` 第 24 行），lock 进 ZIP（`scripts/source_bundle.py` 第 41–47 行）。
- `publication.license` 在权利批准前**必须缺席**；`validate_registry.py` 第 273–274 行与
  `package_release.py` 第 43–44 行会拒绝无 license 的发布。
- `source.status: derived` 与 `publication.rights_status: review-required` 是两件事：
  前者描述来源类别（`catalog/schema-package.schema.yaml` 第 86 行），后者是发布权利门
  （第 100 行）；不得用前者替代后者。

### 3.3 `source.lock.yaml` 示例（Package Artifact Lock v1，未提交）

```yaml
lock_version: 1
package:
  id: ca.protocol.nas-5gsm.modification-request
  version: 0.1.0
  snapshot_id: ca-protocol-nas-5gsm-modification-request-20261210
  kind: protobuf-schema           # 新增 enum 值；必须等于 manifest.contract.kind
source:
  kind: derived                   # 既有 enum：ca-authored/owner-supplied/upstream-pinned/derived
  product: "3GPP TS 24.501"
  product_version: "V19.6.2"
  notes: >-
    Structure derived from TS 24.501 V19.6.2 table 8.3.7.1.1 and clause 9.11.4;
    no specification prose is reproduced. Generated artefacts are committed so the
    byte identity of the package does not depend on a locally installed protoc.
files:
  # 与 manifest.files[] 集合必须完全相等；每个文件逐字节锁定
  - {path: proto/nas_options.proto,                  byte_length: 11697, git_blob_sha1: "<40 hex>", source_path: proto/nas_options.proto}
  - {path: proto/nas_5gsm_common.proto,              byte_length: 12808, git_blob_sha1: "<40 hex>"}
  - {path: proto/nas_5gsm_ies.proto,                 byte_length: 91981, git_blob_sha1: "<40 hex>"}
  - {path: proto/nas_5gsm.proto,                     byte_length: 16900, git_blob_sha1: "<40 hex>"}
  - {path: evidence/nas_schema.descriptor.pb,        byte_length: 80934, git_blob_sha1: "<40 hex>"}
  - {path: generated/python/nas_options_pb2.py,      byte_length: 8877,  git_blob_sha1: "<40 hex>"}
  # ... 其余生成文件、rules/*.json、evidence/toolchain.json ...
metadata:
  # 最小方案：生成溯源放 metadata（additionalProperties: true，零 schema 改动）
  protoc_version: "37.0"
  protoc_version_output: "libprotoc 37.0"
  protobuf_runtime: "7.37.0"
  schema_version: "1.1.0"
  languages: [python]
  executable: false
  product_acceptance: NOT_RUN
```

> 上面 `byte_length` 的数字取自写作时 HEAD `f70d902` 下的实际字节数（`nas_options.proto`
> 11697、`nas_5gsm_common.proto` 12808、`nas_5gsm_ies.proto` 91981、`nas_5gsm.proto` 16900、
> descriptor 80934）；正式注册时以迁移后的文件重新计算。**不要**把这些示例数字直接当最终值。

### 3.4 `catalog/index.yaml` 条目（未提交）

```yaml
  - id: ca.protocol.nas-5gsm.modification-request
    family: protocol-schema        # 若未扩展 family，则为 other
    manifest: packages/ca/protocol/nas-5gsm-modification-request/manifest.yaml
    version: 0.1.0
    status: draft                  # 必须等于 manifest.package.status（validator 第 292-293 行）
    audience: internal             # 必须等于 publication.audience（第 294-295 行）
    portal_visible: false          # 必须等于 publication.portal_visible（第 296-297 行）
    public_release_enabled: false  # 必须等于 publication.release_enabled（第 298-299 行）
```

`catalog` 条目的 `id` 必须有对应 manifest（validator 第 284–285 行），manifest 的路径必须与
实际位置一致（第 286–289 行），且 catalog 的 id 集合与 manifest 集合必须完全相等
（第 301–302 行）——注册是"manifest + lock + catalog 条目"三件套，缺一不可
（`CONTRIBUTING.md` 第 5 行）。

### 3.5 generated artifacts / descriptor set 如何被锁覆盖、漂移如何被证明

| 证据链 | 机制 | 实现位置 |
| --- | --- | --- |
| `files[]` 声明生成物与 descriptor | `document_kind: protobuf-generated-code` / `protobuf-descriptor-set` + `sha256`（SHOULD） | manifest（本提案新增 enum） |
| 字节身份 | lock `byte_length` + `git_blob_sha1`，validator 逐文件复算；集合必须与 manifest 相等 | `scripts/validate_registry.py` 第 217–228 行 |
| 源→生成物（compile + byte drift） | 用 pin 的 protoc 重新生成到临时目录，与提交的 8 个生成文件 + descriptor set **逐字节**比对；不同即非零退出 | `scripts/generate_nas_proto.py` 第 81–103 行（`--check`）；`tests/test_nas_proto_schema.py` 第 118–134 行的 unittest 版本 |
| descriptor 可解析 + 文件集合 | `FileDescriptorSet.ParseFromString`，断言含 4 个 `.proto` + `google/protobuf/descriptor.proto` | `tests/test_nas_proto_schema.py` 第 165–179 行 |
| descriptor 语义与规范一致 | descriptor 与规范文本/图表独立编码的 fixture 对拍（bit 坐标、IEI、长度、presence） | `tests/test_nas_proto_schema.py`（`SpecDerivedComparisonTests` 等）+ `evidence/spec-bit-expectations.json` |
| 生成代码可导入、类型可用 | import 生成模块、检查 `.pyi` 结构；Pyright 是**本地** gate，不在 CI | `tests/test_nas_proto_schema.py` 第 181–192 行；`evidence/pyright-report.json` |
| 发布 ZIP 字节一致 | `source_bundle.py` 生成确定性 ZIP；release workflow 重新下载并 `cmp` | `scripts/source_bundle.py` 第 57–73 行；`.github/workflows/release.yml` 第 53–105 行 |

**G2 的 CI gate 必须证明"重生成 = 已提交"，而不是"已提交能被解析"。** 前者需要 protoc；
后者不需要。今天 CI 只有后者，因此本提案把前者列为 G2 的 MUST。

**锁更新纪律：** 生成物/descriptor/lock 的哈希只允许在"同一次提交里确实重新生成"时一起更新；
禁止为了通过 CI 手工改 lock。`--check` 会抓住"改了 .proto 却没重新生成"和"重新生成却忘了
更新提交物"两种漂移。

### 3.6 与现有 5 个包的隔离

- 新 kind 的分支只增不改：`is_openapi_bundle` 是显式字符串比较（第 203 行），
  OpenAPI 专属 closure/overlay 检查（第 230–253 行）不会被新 kind 进入。
- 新包不改变 manifest 数量以外的任何全局约束：`catalog` 一致性（第 278–302 行）、
  capability inventory 的 `standardRef` 唯一性（第 320–414 行）都按 kind/内容判定；
  protobuf 包的 JSON 证据中**不要**使用 `standardRef` 作为规则引用键（否则非 inventory 包
  的误伤检查第 350–361 行可能触发），规则引用应使用 `condition_rule_id` /
  `spec_ref` 之类的自有键。
- 回归验收：扩展后 `python scripts/validate_registry.py` 仍须对既有 5 个包输出 PASS。

---

## 4. 版本与不可变性

### 4.1 四个独立版本维度（不得互相替代）

| 维度 | 载体 | 当前值（验证分支） | 语义 |
| --- | --- | --- | --- |
| **CA package version** | `manifest.package.version` / `lock.package.version` | 验证分支未注册；正式注册建议 `0.1.0` | Registry 分发版本；SemVer；**发布后不可变**（`docs/package-format.md` 第 16 行） |
| **protobuf schema_version** | `.proto` 的 `FileOptions (nas_file).schema_version`（`nas_5gsm_ies.proto`、`nas_5gsm.proto`、`nas_5gsm_common.proto`、`nas_options.proto` 均声明） | 整改后为 `"1.1.0"`（写作基线 HEAD 为 `"1.0.0"`） | ProtoBuf 结构/ABI 的版本；与 package version 独立 |
| **protoc pin** | `evidence/toolchain.json` 的 `protoc.version` + `assets.{windows_x86_64,linux_x86_64}.sha256`；CI `.github/workflows/validate.yml`；正式方案另存 `contract.proto.protoc` | `37.0`（win64 sha256 `52c6d9c7…98ec54`；linux sha256 `afa8f400…c6ba88`） | 生成器身份；换版本会改变生成代码与 descriptor 字节 |
| **TS 规范 pin** | `evidence/toolchain.json` 的 `source_specifications`；manifest `contract.specifications[]` | TS 24.501 V19.6.2（官方档案日期 2026-03-23、OpenAMSM 快照导入 2026-11-16）、TS 24.007 V19.5.0、TS 24.008 V19.5.0 | 语义依据；与 CA package 版本独立（`docs/versioning-and-provenance.md` 第 5–12 行的原则） |

写作提示：HEAD `f70d902` 上 `schema_version` 为 `1.0.0`；整改后为 `1.1.0`。正式注册时以
**当时提交的**值为准，并把它写进 `contract.proto.schema_version`。

### 4.2 版本规则

1. **package version**：破坏性 schema 变更（删除字段、改字段号、复用 reserved 字段号、
   改 enum 数值含义、改 wire 语义）→ major；新增字段/新增 IE（字段号从 ≥200 分配，遵循
   `packages/ca/protocol/nas/v1/README.md` 第 106–111 行的 reserved ABI 策略）→ minor；
   纯文档/证据修正 → patch。任一发布版本发布后字节不可变。
2. **schema_version**：登记注册时冻结顶层消息字段号（1–21、100）与嵌套消息字段号，并建立
   字段号 golden；改字段号 = 破坏性变更 = 新 package version。`schema_version` 的 bump
   必须与 package version 的变更**成对解释**，不能只 bump 一个。
3. **protoc pin**：升级 protoc 是**显式变更**：重新生成、更新 `contract.proto.protoc`、
   更新 `evidence/toolchain.json`、更新 manifest/lock 中所有受影响文件哈希、必要时 bump
   package version。禁止"用另一版本 protoc 生成但声称是 37.0"。
4. **TS 规范 pin**：规范版本变化（如 V19.6.2 → 后续 release）单独记录，即使 CA package
   只 bump 一次（`docs/versioning-and-provenance.md` 第 20 行）；不得把规范版本当作 package
   version。
5. **生成物"提交但视为构建产物"**：
   - 提交理由：CI 在**不装 protoc** 时仍能验证/导入/审查；reviewer 能看懂实际生成的 Python；
     lock 能覆盖它们；消费者拉包即用。
   - 纪律：生成物**禁止手改**；任何字节变化必须来自 pin 的 protoc 重新生成；`--check` 与
     lock 双重保证。
   - 文本/二进制属性：`.pb` 必须 `binary`（否则 Git blob 身份受换行影响），`.py`/`.pyi`
     按文本 `eol=lf`。
6. **hash ≠ 权利**：`sha256`/`git_blob_sha1` 证明字节身份，不证明作者、正确性或再分发许可
   （`docs/versioning-and-provenance.md` 第 25 行）。因此本提案即使把 lock 与漂移门做全，
   也不会把 `rights_status` 变成 `approved`。

### 4.3 不可变性执行链

```text
开发者改 .proto
  → 必须用 pin 的 protoc 重新生成（--check 通过）
  → manifest files[].sha256 + lock files[].git_blob_sha1 同步更新（否则 validator 失败）
  → 包版本按 §4.2 规则 bump（发布前可改；发布后不可变）
  → 发布：tag = manifest.release.tag 唯一匹配（package_release.py 第 22–31 行）
  → Release asset 重新下载并逐字节 cmp（release.yml 第 53–105 行）
```

---

## 5. 接入步骤与验收

### 5.1 分期步骤

| 阶段 | 步骤 | 产出 | 前置条件 |
| --- | --- | --- | --- |
| **S0** | 权利决定与授权范围确认 | owner 对"TS 24.501 事实表派生 schema 是否可公开注册/再分发"的书面决定 | 当前 `rights_status: review-required`；**本提案不越过此门** |
| **S1** | Registry 扩展 PR（不含包） | §2.2–§2.3 的 schema/enum/validator 改动 + 负向测试 | 只改 `catalog/`、`contracts/`、`scripts/`、`docs/` |
| **S2** | protoc 供给与漂移 CI | `.github/workflows/validate.yml` 新 job + per-platform 资产哈希 + 通用检查脚本 | S1 合入；protoc 37.0 资产哈希可取得 |
| **S3** | 包注册 PR | 正式目录 + `manifest.yaml` + `source.lock.yaml` + `catalog/index.yaml` + 迁移/复制源与生成物 | S1 合入；包状态 `draft`、`release_enabled: false`、`rights_status: review-required` |
| **S4** | 验证转正 | `validation.status: not-run → passed`（仅当 S2 的 gate 在 CI 全绿） | S2/S3 |
| **S5** | 发布（当前明确不做） | `package.status: released`、`rights_status: approved`、license、`release_enabled: true`、tag、GitHub Release | S0 + S4 + builder 扩展 |

每一步都是独立可审查的 PR；不存在"一个大 PR 直接注册并发布"。S1 与 S3 分开，是为了让
schema 扩展可以单独评审、单独回滚，而包注册 PR 只包含数据。

### 5.2 `validation.required_profiles` 建议列表与判定方式

`required_profiles` 是自由字符串数组（`catalog/schema-package.schema.yaml` 第 112–114 行），
新增这些名字**不需要** schema 改动；但实现时必须让每一 profile 都有真实判定，否则就是自证。

| Profile | 判定方式 | 何时可用 |
| --- | --- | --- |
| `package-artifact-lock-v1` | `validate_registry.py` 用 package-artifact-lock 校验，集合/字节/blob 全等 | G1 起 |
| `protobuf-schema-proto3` | manifest `contract.proto.syntax == proto3`；descriptor 语法字段核对 | G1 起 |
| `protoc-pinned-37.0` | 重新生成所用 protoc 的 `--version` 与 manifest/`toolchain.json` 完全一致 | G2 起 |
| `protobuf-compile-pass` | pin 的 protoc 对 `contract.proto.sources` 全量编译 exit 0 | G2 起 |
| `protobuf-descriptor-drift-zero` | 重新生成的 descriptor set 与提交的 `evidence/*.descriptor.pb` 逐字节相等 | G2 起 |
| `protobuf-generated-code-drift-zero` | 重新生成的 8 个 `_pb2.py`/`.pyi` 与提交物逐字节相等 | G2 起 |
| `protobuf-evidence-fixture-agreement` | descriptor 与 `evidence/spec-bit-expectations.json` 等规范派生 fixture 对拍通过 | G2 起（本地已可运行） |
| `runtime-non-executable` | 包内无 NAS codec 实现；`evidence/conformance.json` 声明 `nas_binary_encoding: NOT_IMPLEMENTED` | G1 起 |
| `product-acceptance-not-run` | 显式声明未做产品验收 | G1 起 |

**强制力建议（SHOULD，但 G2 起实质必需）：** 在 `validate_registry.py` 中按 kind 定义
"必须包含的 profile 集合"，缺失即 `ERROR:` 退出；同时 CI 必须真的执行对应 gate，而不是
只检查字符串存在。否则 `validation.status: passed` 可以在什么都没测的情况下被写出来——
这正是 `docs/release-status.md` 第 89–91 行强调的 `NOT_RUN` 诚实性问题。

### 5.3 CI job 形态（建议）

在 `.github/workflows/validate.yml` 中新增一个独立 job（不改动既有 `registry` job 的语义）：

```yaml
  protobuf:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
          cache: pip
      - name: Install validation dependencies
        run: python -m pip install -r requirements.txt
      - name: Provision the pinned protoc (fail closed on checksum mismatch)
        shell: bash
        run: |
          set -euo pipefail
          # 资产/哈希来自 manifest 声明的 protoc pin；Linux 资产哈希不得复用 Windows 的
          curl -fsSLo "$RUNNER_TEMP/protoc.zip" \
            "https://github.com/protocolbuffers/protobuf/releases/download/v37.0/protoc-37.0-linux-x86_64.zip"
          echo "<linux-asset-sha256>  $RUNNER_TEMP/protoc.zip" | sha256sum -c -
          unzip -q "$RUNNER_TEMP/protoc.zip" -d "$RUNNER_TEMP/protoc"
          echo "$RUNNER_TEMP/protoc/bin" >> "$GITHUB_PATH"
      - name: Prove descriptor and generated-code drift is zero
        run: python scripts/validate_protobuf_package.py --package-id ca.protocol.nas-5gsm.modification-request
      - name: Run the protobuf package tests with the pinned compiler
        env:
          NAS_PROTOC: ${{ runner.temp }}/protoc/bin/protoc
        run: python -m unittest tests.test_nas_proto_schema -v
```

要求：

- protoc 下载必须校验和验证；**不允许**因为"没装 protoc"而 skip 掉漂移 gate。本地环境可以
  skip（现有测试的 `skipTest` 行为），但 CI 的 protobuf job 必须以 pin 的 protoc 真实执行。
- 若 gate 无法执行（下载失败/哈希不符），该 job 必须失败，而不是回退为 `NOT_RUN` 通过；
  这与 `docs/ci-gate-provisioning.md` 第 31–46 行的诚实性模式一致。
- 新 job 由 `scripts/validate_workflows.py` 的结构检查覆盖（每 step 有 `run`/`uses`、
  无重复键）；该脚本在 `validate.yml` 第 27 行执行。
- 正式实现时建议新增通用脚本（读取 manifest 的 `contract.proto`，把
  `generate_nas_proto.py` 的临时目录/逐字节比较逻辑泛化），而不是把第二个包路径硬编码进
  `generate_nas_proto.py` 的常量（HEAD 第 36–47 行）。

### 5.4 验收清单

| # | 命令/检查 | 期望 |
| --- | --- | --- |
| A1 | `python scripts/validate_registry.py` | `PASS: 6 package manifest(s), ...`（5 既有 + 1 新）；无 protobuf 相关错误 |
| A2 | `python -m unittest discover -s tests -v` | 全绿；protobuf 测试在 CI 中 **0 skip**（本地无 protoc 时允许 skip；HEAD 基线为 2） |
| A3 | `python -m unittest tests.test_nas_proto_schema -v` | HEAD 基线：`Ran 52 tests ... OK (skipped=2)`；实现后（含 S2 的 pin protoc）应无 skip |
| A4 | `python scripts/validate_protobuf_package.py --package-id ...`（S2 后） | exit 0：descriptor + 8 生成文件与 pin protoc 重生成结果逐字节一致 |
| A5 | 负向：手工改 1 字节 descriptor 后跑 A4 | 非零退出并指出 `evidence/nas_schema.descriptor.pb` 漂移 |
| A6 | 负向：改 1 字节生成文件后跑 A1/A4 | A1 报 lock git blob mismatch；A4 报 generated drift |
| A7 | 负向：从 manifest 删掉一个 `.proto` 但保留 lock | A1 报 `Source Lock / Registry file set mismatch`（第 217–221 行） |
| A8 | `python scripts/build_portal.py --output dist/site` | 构建成功；catalog.json 中该包 `contractKind: protobuf-schema`（portal 不硬编码 kind 显示，`portal/assets/app.js` 第 9、18 行） |
| A9 | 权利门：`python scripts/package_release.py --tag schema-ca-protocol-nas-5gsm-modification-request-v0.1.0` | 必须拒绝（`package.status is not released` / rights 未 approved / 无 license）；不得产出 ZIP |
| A10 | `git tag --list 'schema-*'` | 不新增 tag；`release.status: not-released` |
| A11 | `grep -n "release_enabled" .../manifest.yaml` | `false` |
| A12 | `grep -n "rights_status" .../manifest.yaml` | `review-required`，且无 `license` 字段 |

### 5.5 权利门（本提案的硬边界）

- `publication.release_enabled: false`：主机门（`validate_registry.py` 第 264–276 行、
  `package_release.py` 第 39–40 行）。
- `publication.rights_status: review-required`：不是 `approved`，也不是 `not-applicable`；
  `docs/sign-off-dossiers.md` 第 158–164 行说明两个发布门都要求字面量 `approved`。
- 无 `license`：`validate_registry.py` 第 273–274 行、`package_release.py` 第 43–44 行会拒绝。
- 权利决定由 repository owner 记录；决定前**不注册、不发布、不打 Tag、不再分发**
  （`packages/ca/protocol/nas/v1/README.md` 第 195–210 行；
  `docs/publication-and-rights.md` 第 11–19 行；`CONTRIBUTING.md` 第 19–25 行）。
- 本文档不声称、也不推断权利已被批准。

---

## 6. 明确不做的事

1. **不引入第二套 NAS IE 定义。** `conditional-rules.json` / `ie-inventory.json` 的元数据
   随包提交，但不得在 manifest 或新的 YAML/JSON 里再定义一份 IEI/format/长度；descriptor
   是唯一生成器输入（`packages/ca/protocol/nas/v1/docs/design.md` 第 7–15 行；
   `README.md` 第 18–21 行）。
2. **不创建并行的 CA Protocol IR。** 不新增"协议中间表示"文件；结构在 message/field，
   NAS 编码事实在 custom options，生成器只读 `FileDescriptorSet` + 规则 ID。
3. **不在本 PR / 本分支注册。** 不添加 `manifest.yaml`、`source.lock.yaml`，不改
   `catalog/index.yaml`，不把 `packages/ca/protocol/nas/v1/` 移入正式布局——本文只是设计。
4. **不发布、不打 Tag、不做 GitHub Release。** 不设置 `release_enabled: true`，不写
   `license`，不改 `rights_status`；S5 的发布在当前授权之外。
5. **不修改已注册的包、catalog 条目或公开契约。** 扩展只增不改；既有 5 个包的 manifest、
   lock、catalog 字段与校验结果必须保持不变。
6. **不把 ProtoBuf schema 说成 NAS codec。** ProtoBuf 序列化成功不是 NAS 二进制编解码；
   包内 `evidence/conformance.json` 的 `nas_binary_encoding: NOT_IMPLEMENTED` 必须保留
   （`README.md` 第 212–220、280–293 行）。
7. **不做 Compiler Interface Package（SR-030）/ `/2` 打包。** Protobuf 包是 Registry
   schema 包，不是 Compiler Package Manifest；不得用 Registry manifest 冒充 Compiler Manifest
   （`docs/architecture.md` 第 20–24 行）。
8. **不把 NGAP 转成 Protobuf。** NGAP 保持 ASN.1/APER 为权威源，
   `packages/ca/protocol/nas/v1/docs/design.md` 第 192–193 行已给出边界。
9. **不为了"最小"而新增 lock schema 或提升 `schema_package_version`。** 只做增量枚举/属性；
   `schema_package_version: 1`、`lock_version: 1` 保持不变。
10. **不声称 Rights 已批准、不声称扩展已实现、不声称验证已通过。** 本文所有"将/应/建议"
    都不是既成事实；`validation.status` 在实现且测量前保持 `not-run`。

---

## 7. 与当前 PR #39 的关系

- **分支/提交**：`feat/nas-proto-schema-validation-20261210`，HEAD
  `f70d902fe2cdcd5e3ef06c1bdc8ff482f43d0e5f`（PR #39，Draft）。本提案是**文档级**产出，
  不改变该分支的代码与数据。
- **临时布局保持不变**：PR #39 继续使用 `packages/ca/protocol/nas/v1/` 作为技术验证布局，
  继续**没有** `manifest.yaml` / `source.lock.yaml`，继续**不在** `catalog/index.yaml`。
  `scripts/validate_registry.py` 第 100 行只扫描 `manifest.yaml`，因此该目录对 Registry CI
  不可见——这是 PR #39 能保持"未注册但 CI 绿"的机制。
- **Registry 保持 Draft**：不把验证分支描述为"正式 Registry Package 已完成"；不注册、
  不发布。PR #39 若合并，也只是合并一个**未注册的验证资产**；注册需要后续的 S1（扩展）与
  S3（包注册）分开的评审。
- **与并行的修订工作的关系**：该分支的工作树在写作期间正被并行修订，涉及
  `.proto`/生成脚本（规则注册表内嵌、生成器投影、schema_version 调整）、CI 的 protoc 供给、
  `README`/`design`/证据文件以及测试。本提案**不依赖**这些修订的完成，也不评价其正确性；
  它们属于 PR #39 的实现细节，而本提案讨论的是"Registry 如何接纳 protobuf schema 这一类包"。
  正式注册时以**合并后的最终字节**重新计算 manifest/lock 哈希并重跑漂移 gate。
- **评审口径**：评审 PR #39 时，`docs/nas-proto-schema-validation-20261210.md` 第 44–51 行
  与 `packages/ca/protocol/nas/v1/README.md` 第 280–293 行的"Registry integration is
  unresolved / Known limitations 8"应更新为指向本提案（"扩展方案见
  `docs/registry-protobuf-extension.md`"），但**不得**在扩展实现前把状态改成"已注册"。

---

## 8. 复核者可验证的断言

以下命令均可在仓库根目录直接执行；"期望"是写作时（2026-12-10，HEAD `f70d902`）的实际结果。
若仓库已被并行修订，先按 V0 确认基线。

**整改后（同一分支）的差异**：PR #39 已完成第二轮复核整改，因此 V12 的"CI 不装 protoc"、
V16/V17 的 `schema_version`/`52 tests` 已变化：CI 现在安装固定 protoc 37.0 并执行
`generate_nas_proto.py --check`；`schema_version` 为 `1.1.0`；NAS package 测试为 77（全仓
176）。`catalog/`、`contracts/`、`validate_registry.py`、`source_bundle.py` 未被整改修改，
故 V1–V11 的缺口断言仍然成立——这正是本提案仍待实施的部分。

| # | 命令 | 期望 |
| --- | --- | --- |
| V0 | `git rev-parse HEAD` | `f70d902fe2cdcd5e3ef06c1bdc8ff482f43d0e5f`（本文基线） |
| V1 | `grep -n "protobuf" catalog/schema-package.schema.yaml` | 无输出（exit 1）→ 今天没有 protobuf kind |
| V2 | `grep -nE "protobuf\|proto" catalog/*.yaml contracts/*.yaml` | 无输出 → catalog/contracts 均无 protobuf 语义 |
| V3 | `grep -n -A9 "      kind:" catalog/schema-package.schema.yaml` | 第 41–49 行 7 个既有 kind，无 `protobuf-schema` |
| V4 | `grep -n "document_kind" -A1 catalog/schema-package.schema.yaml` | 第 74–75 行 6 个既有取值，无 protobuf 文件类型 |
| V5 | `grep -n "rights_status" -A1 catalog/schema-package.schema.yaml` | 第 99–100 行含 `review-required` |
| V6 | `grep -n "additionalProperties: false" catalog/schema-package.schema.yaml` | 第 38 行（contract）与第 70 行（files item）→ `proto` 块必须显式新增 |
| V7 | `grep -n "kind:" -A1 contracts/package-artifact-lock.schema.yaml` | 第 20–21 行 4 个既有 kind，无 `protobuf-schema` |
| V8 | `grep -n "yaml.safe_load(raw.decode" scripts/validate_registry.py` | 第 141 行：无条件 YAML 解析（硬阻塞点） |
| V9 | `grep -n '"openapi-bundle", "owner-contract-bundle"' scripts/validate_registry.py` | 第 255 行：必须锁的 kind 列表（防御性冗余） |
| V10 | `grep -n "required_profiles" scripts/validate_registry.py` | 无输出 → profile 列表今天不被校验 |
| V11 | `grep -n "SUPPORTED_KINDS" -A8 scripts/source_bundle.py` | 第 10–17 行 6 个 kind，无 protobuf |
| V12 | `git show HEAD:.github/workflows/validate.yml \| grep -c protoc`；`grep -n "protobuf" requirements.txt` | `0` → 基线 HEAD 的 CI 不装 protoc；`requirements.txt` 只有运行时 `protobuf==7.37.0`（第 4 行）。工作树可能已由并行修订加入 protoc 供给，属预期 |
| V13 | `grep -n "packages/ca/protocol/nas/v1/**/*.pb binary" .gitattributes` | 第 5 行：binary 规则绑定当前路径 |
| V14 | `git ls-tree --name-only HEAD packages/ca/protocol/nas/v1/` | 无 `manifest.yaml` / `source.lock.yaml` |
| V15 | `grep -n "protobuf" catalog/index.yaml`（或直接读文件） | 无输出 → 未注册 |
| V16 | `git show HEAD:packages/ca/protocol/nas/v1/nas_5gsm_ies.proto \| grep -n schema_version` 等 | HEAD 上命中 `nas_5gsm_ies.proto` 第 29 行、`nas_5gsm.proto` 第 37/57 行、`nas_options.proto` 第 262/270 行（值 `1.0.0`）；工作树并行修订可能已改值 |
| V17 | 在独立的 HEAD worktree 上（`git worktree add`，避免影响并行修订）跑 `python -m unittest tests.test_nas_proto_schema -v` | 写作基线 `Ran 52 tests ... OK (skipped=2)`；整改后为 `Ran 77 tests ... OK`（CI 装了 protoc，无 skip） |
| V18 | `python scripts/validate_registry.py` | 写作时 `PASS: 5 package manifest(s), 3 capability inventory payload(s), ...`；两个可选 gate `NOT_RUN`（Registry schema 未变，故该结果应与工作树修订无关） |
| V19 | 逐文件 YAML 解析实验（见下） | `.proto` → `ScannerError`；`_pb2.py` → `ParserError`；`.pyi` → `ScannerError`；`.pb` → `UnicodeDecodeError` |
| V20 | `git status --short \| grep "registry-protobuf-extension"` | 本提案只新增 `docs/registry-protobuf-extension.md`（`??` 状态）；`git status` 中其它 modified/untracked 文件来自并行修订，不是本文产出；本文不修改任何 Registry/NAS 文件 |

注：V12、V16、V17 的计数是提案写作时（`f70d902`/`a83c939`）的历史记录。2026-12-11 复核整改后的
PR head `5ed5b24` 上实测为：`tests.test_nas_proto_schema tests.test_nas_spec_fixture` 共 90
项（本地带外部 DOCX 时 90 passed；CI 形态 88 passed + 2 skipped by design），全仓
`unittest discover -s tests` 共 189 项（本地带外部源 `skipped=6`）。命令与结果见
`packages/ca/protocol/nas/v1/evidence/commands.md` §1a/§1b/§3。

V19 的可复现实验（与 `scripts/validate_registry.py` 第 141 行同语义）：

```sh
python - <<'PY'
import pathlib, yaml
p = pathlib.Path("packages/ca/protocol/nas/v1")
for name in ("nas_options.proto",
             "generated/python/nas_options_pb2.py",
             "generated/python/nas_options_pb2.pyi",
             "evidence/nas_schema.descriptor.pb"):
    raw = (p / name).read_bytes()
    try:
        yaml.safe_load(raw.decode("utf-8"))
        print(name, "parsed")
    except Exception as exc:
        print(name, type(exc).__name__)
PY
```

期望输出：

```text
nas_options.proto ScannerError
generated/python/nas_options_pb2.py ParserError
generated/python/nas_options_pb2.pyi ScannerError
evidence/nas_schema.descriptor.pb UnicodeDecodeError
```

**写作时未执行/未验证的事项（不得当成已通过）：** 未实现本提案的任何 schema/validator 改动；
未安装 protoc，因此未执行 `--check`（相关测试被 skip）；未做任何注册或发布；权利未批准。

---

## 附录 A：未来实现会触及的文件清单

| 文件 | 改动 | 必要性 |
| --- | --- | --- |
| `catalog/schema-package.schema.yaml` | `contract.kind` + `protobuf-schema`；`contract.proto` 子块；`files[].document_kind` 3 个新值；`serialization` + `protobuf` | MUST / SHOULD |
| `contracts/package-artifact-lock.schema.yaml` | `package.kind` + `protobuf-schema`；（可选）顶层 `protobuf` 块 | MUST / OPTIONAL |
| `scripts/validate_registry.py` | 按 `document_kind` 分派文件校验（第 140–169 行）；profile 强制校验；kind 列表（防御性） | MUST / SHOULD |
| `scripts/source_bundle.py` | `SUPPORTED_KINDS` + `protobuf-schema` | G3 MUST |
| `scripts/generate_nas_proto.py` 或新 `scripts/validate_protobuf_package.py` | 由 manifest `contract.proto` 驱动；pin protoc 重生成 + 逐字节比较 | G2 SHOULD/MUST |
| `.github/workflows/validate.yml` | 新 protobuf job（protoc 供给 + drift + 测试） | G2 MUST |
| `.gitattributes` | `.pb binary` 规则泛化到正式路径 | SHOULD（迁移前 MUST） |
| `packages/ca/protocol/nas/v1/evidence/toolchain.json` | 补 Linux 资产 sha256（或容器 digest） | G2 MUST |
| `catalog/index.yaml` | 新包条目 | G1 MUST（注册本身） |
| `packages/ca/protocol/nas-5gsm-modification-request/manifest.yaml` | 新增 | G1 MUST |
| `packages/ca/protocol/nas-5gsm-modification-request/source.lock.yaml` | 新增 | G1 MUST |
| `docs/package-format.md`、`docs/architecture.md`、`docs/validation-and-release.md`、`docs/versioning-and-provenance.md` | 增加 protobuf 布局/验证层/版本维度；修正"YAML 唯一规范格式"的表述 | SHOULD（与 S1 同 PR） |
| `tests/test_validate_registry*`（建议新增负向测试） | 覆盖"未知 kind 拒绝""protobuf 文件不被 YAML 解析""lock 集合不一致失败" | SHOULD |
| `portal/index.html` / `portal/assets/app.js` | 可选 protobuf 筛选 | OPTIONAL |

## 附录 B：与现有已注册包的兼容性检查

扩展合入后必须原样保持：

1. `catalog/index.yaml` 5 个条目全部仍通过（`validate_registry.py` 第 278–302 行的
   catalog/manifest 一致性）。
2. 3 个 capability inventory 的 `standardRef` 唯一性/文档一致性 gate 不变
   （第 320–414 行；当前实测 `PASS: 3 capability inventory payload(s)`）。
3. 两个可选 gate 继续诚实报告 `NOT_RUN`（第 420–424、472–476 行；
   `.github/workflows/validate.yml` 第 52–98 行的断言）。
4. `package_release.py` 的 5 项发布拒绝条件不变（第 37–46 行）；
   `tests/test_release_guard.py` 继续通过。
5. `catalog.schema.yaml`、`source-bundle-lock.schema.yaml` 不被修改（本提案不使用/不需要它们）。
