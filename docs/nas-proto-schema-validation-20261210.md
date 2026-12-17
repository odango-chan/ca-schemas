# NAS ProtoBuf schema 技术验证（2026-12-10）

状态：**技术验证分支 / Draft PR，不合并、不发布、不打 Tag。**

本文件是仓库级索引；实现、验证证据和完整设计在
[`packages/ca/protocol/nas/v1/`](../packages/ca/protocol/nas/v1/)：

- [README（范围、验证矩阵、边界、限制）](../packages/ca/protocol/nas/v1/README.md)
- [完整 IE Inventory](../packages/ca/protocol/nas/v1/docs/ie-inventory.md)
- [设计与 ProtoBuf 表达力评估](../packages/ca/protocol/nas/v1/docs/design.md)
- [**Phase A：可执行规则元数据与 0xC9 覆盖矩阵**](../packages/ca/protocol/nas/v1/docs/phase-a-rule-readiness.md)
- [Free5GC NAS v1.3.1 映射分析](../packages/ca/protocol/nas/v1/docs/free5gc-mapping.md)
- [命令与实测结果](../packages/ca/protocol/nas/v1/evidence/commands.md)

## 结论摘要

1. 以 3GPP TS 24.501 V19.6.2 PDU SESSION MODIFICATION REQUEST 为样例，ProtoBuf +
   Custom Options 能够完整描述 21 个 IE（4 M + 17 O）及其嵌套结构（QoS rule、
   packet filter、QoS flow description、mapped EPS、ePCO、MBS、Service-level-AA、
   Non-3GPP delay budget、URSP reports、Non-3GPP device information）。
2. 使用官方 protoc 37.0 生成 Python `_pb2.py` + `.pyi`；PR CI run **48708179689**
   （commit `4f1c58d`）的 `nas-proto-schema` job 成功完成编译与漂移门禁，并执行 90 项 NAS
   测试：88 项通过、2 项依赖外部 DOCX 的表格对拍按设计跳过；`registry` job 也 PASS
   （189 项测试，10 项 skip）。
   CI 安装固定 protoc 37.0（sha256 校验）；Pyright 仍为本地门禁，不作为 CI 结果。
   `spec-bit-expectations.json` 仍作为 CA 维护的独立位/枚举期望与 descriptor 对拍；
   整表 fixture 已按 Rights 方案 B 从当前树删除。两项依赖整表的对拍已在本地对
   SHA-256 固定的 OpenAMSM DOCX 实际执行并通过（17 个 optional IE 与 descriptor 一致、
   Type/Reference 条款与 schema clause 一致，见
   [commands.md §1b](../packages/ca/protocol/nas/v1/evidence/commands.md)）；CI 不配置
   外部源、明确跳过，且不声称独立核验了表 8.3.7.1.1。
3. 独立复核（协议规范复核 + 工程/治理复核）后修正了真实缺陷：ePCO configuration
   protocol 3 bit、Non-3GPP device PDU session type 3 bit/码点 1/2/3/5、maximum
   packet filters 11 bit、QoS rule delete 空 packet filter list、(S)RTP MMII entry
   length octet、17 个 IE 的消息级条件规则、ePCO 长度宽度方向性、QoS flow
   description 的 MO 方向 EPS bearer identity 禁令等。详见
   [设计文档 §12](../packages/ca/protocol/nas/v1/docs/design.md#12-独立复核后的修正2026-12-10)。
4. ProtoBuf **不是** NAS codec：本轮没有任何 NAS 二进制编码/解码实现，也不把
   ProtoBuf Serialize 成功表述为 NAS Codec 已实现。
5. 距离自动生成 NAS Codec 仍需：条件规则引擎、长度/顺序/位打包 generator、
   真实 NAS 向量 conformance、Go/Validator 生成、以及 ca-schemas 的 protobuf package
   治理扩展。
6. 第二轮独立复核整改（P1/P2，2026-12-10）已完成：结构化 `alternate_iei`、oneof
   discriminator 来源、独立 `length_width_rule_id`（ePCO 1/2 字节、Service-level-AA
   0/1/2 字节）、规则注册表嵌入 Custom Options 并随 FileDescriptorSet 序列化、
   Non-3GPP delay budget 最小长度冲突结构化记录、Mandatory Header presence 策略、
   Type/Reference 条款映射断言保留为本地可选测试（需要外部 DOCX）；Free5GC Max packet filters
   Encode 缺陷、CI 固定 protoc 并执行漂移门禁。CI run 48708179689（commit `4f1c58d`）中
   两项外部源测试按设计 skip，本地对同一外部 DOCX 实际执行通过（commands.md §1b）。详见
   [设计文档 §13](../packages/ca/protocol/nas/v1/docs/design.md#13-第二轮独立复核整改2026-12-10)。
   仍保持 OPEN/Draft，未合并、未发布、未打 Tag。
7. 规范来源已重新核验：官方 3GPP 归档 `24501-j62.zip` 重新下载后 sha256
   `ac94ed96…757d9d`、内层 `24501-j62.docx` sha256 `b21fa8f2…819eaa` 均与
   `toolchain.json` 记录一致；官方 DOCX 中由标题定位的表 8.3.7.1.1 的 22 行
   与 OpenAMSM 快照（table 45）逐行完全相同。因此本地表格对拍所依据的快照可追溯到
   官方 TS 24.501 V19.6.2 字节，而不是由其他实现反推。见
   [commands.md §1c](../packages/ca/protocol/nas/v1/evidence/commands.md)。
8. 第三轮独立复核（协议规范 + 工程/治理，2026-12-11）发现并整改了 1 个 P1 与 3 个 P2：
   ePCO container `0023H`/`0024H` 在 MS-to-network 方向应为空 support indicator（原模型
   误建模为 QoS rules / QoS flow descriptions value）；Non-3GPP device IPv6 address/prefix
   改为由 I6ATI/I6APPI 选择的 oneof；DOCX 对拍扩展到 4 M + 17 O 共 21 行并按标题定位表格；
   新增 mandatory 值域字段断言。`element-layout` 结构化 payload 与 bit/enum 期望的 DOCX
   派生作为已知限制记录、本轮不实施。详见
   [设计文档 §15](../packages/ca/protocol/nas/v1/docs/design.md#15-第三轮独立复核与整改2026-12-11)。

## 权利状态

本验证包为 CA-authored、基于 3GPP TS 24.501 条款/事实的派生 schema。按 owner 选择的 Rights 方案 B，
当前树不再提交表 8.3.7.1.1 的整表抽取；本地可从 SHA-256 固定的外部 DOCX 生成临时对照数据，
CI 不配置外部源并跳过两项依赖该表的测试。`rights_status` 仍为 `review-required`；此前公开提交中的
旧文件字节未通过本次删除而清除。分析与决策记录见
[`docs/nas-rights-risk.md`](nas-rights-risk.md)。不得据此声称权利已批准，也不得注册、发布、打 Tag 或再分发。

## 治理说明（重要）

ca-schemas 现有 Registry 只接受 OpenAPI bundle、capability inventory、Owner contract、
codec contract、schema set 等 `contract.kind`；没有 protobuf contract kind 和
generated-code 文件类型。因此本验证包**故意未注册** `catalog/index.yaml`、无
`manifest.yaml`，不进入发布/portal/CI candidate 流程；`validate_registry.py` 不会
扫描它，既有发布门禁不受影响。正式注册前需要一次经评审的 Registry Schema 扩展
（protobuf kind、descriptor 漂移 gate、generated-code 漂移 gate、protoc pin）。
最小扩展方案、manifest/catalog/lock/generated artifacts 的正式组织方式与接入步骤
记录在 [`docs/registry-protobuf-extension.md`](registry-protobuf-extension.md)；
本包仍保持 Draft、未注册、未发布，且在权利确认前不得注册或发布。
