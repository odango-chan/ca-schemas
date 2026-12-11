# Free5GC NAS v1.3.1 映射分析

- 实现基线：`github.com/free5gc/nas v1.3.1`（Go module cache，源码只读）
- 消息文件：`message/pdu_session_modification_request.go`（`message.PDUSessModReq`）
- 角色：**实现参考，不是规范权威**。结构以 3GPP TS 24.501 V19.6.2 Table 8.3.7.1.1 为准。
- 机器可读版本：`../free5gc-mapping.json`

## 1. 总体结论

| 维度 | 结果 |
|---|---|
| Table 8.3.7.1.1 的 optional IE 数 | 17 |
| Free5GC `PDUSessModReq` 声明的 optional IE 字段 | 14 |
| 结构完整实现 | 6（5GSM cause、always-on requested、integrity rate、QoS rules、QoS flow descriptions、IP header compression） |
| 部分实现 | 3（5GSM capability、ePCO、max packet filters：Free5GC 只读取第一字节 3 bit） |
| 以不透明字节透传 | 2（Mapped EPS bearer contexts、Port management information container） |
| 有占位但解码返回 IEToDo | 3（Ethernet header compression、Requested MBS container、Service-level-AA container） |
| 完全没有 | 3（Non-3GPP delay budget 73、URSP rule enforcement reports 36、Non-3GPP device information 7C） |

**关键结论：** Free5GC v1.3.1 的 struct 不能作为 NAS IE 清单的完整来源；若按 Go struct
反推 schema，会遗漏 3 个 Rel-19 IE，并把 2 个可结构化 IE 简化为字节数组。本 ProtoBuf
schema 按 TS 24.501 补全，且不修改 Free5GC。

## 2. 逐 IE 映射

| # | IE | IEI | Free5GC 字段 / 类型 | 覆盖 | 差异与说明 |
|---|---|---|---|---|---|
| 5 | 5GSM capability | 28 | `Capability5GSM *ie.Capability5GSM` | PARTIAL | Go struct 仅建模 octet1 的 TPMIC/ATSSS-ST/EPT-S1/MH6-PDU/RQoS 与 octet2 bit1 APMQF；未建模 RTPMMII、ATSSS-LL、MPTCP、MPQUIC-UDP/IP、MPQUIC-E、E8PCPDEI 及 spare octets |
| 6 | 5GSM cause | 59 | `Cause5GSM *ie.Cause5GSM` | STRUCTURAL | 1-octet cause |
| 7 | Max number of supported packet filters | 55 | `MaxNumOfSupportedPktFilters *ie.MaxNumOfSupportedPktFilters` | PARTIAL | **Decode 缺陷 + Encode 缺陷。** 解码 `UnmarshalBinary` 只用 `Get3Bits86(value[0])` 读取第一个 value octet 的 bits 8..6，从不读取第二个 value octet；编码 `MarshalBinary` 只返回一个 value octet（`make([]byte, 1)` + `Set3Bits86`），而 TS 24.501 定义的是跨两个 value octet 的 11-bit 字段（17..1024）。Go struct 字段为 `uint8`，无法表示 17..1024。详见 §3。 |
| 8 | Always-on PDU session requested | B | `AlwaysonPDUSessReq *ie.AlwaysonPDUSessReq` | STRUCTURAL | type 1 IE；Go 常量用 `0xB0` 表示 IEI 与 value 同 octet |
| 9 | Integrity protection maximum data rate | 13 | `IntegrityProtectionMaxDataRate *ie.IntegrityProtectionMaxDataRate` | STRUCTURAL | 两个 rate 码点 |
| 10 | Requested QoS rules | 7A | `ReqQosRules *ie.QosRules` | STRUCTURAL | QoS rule / packet filter / component 均有 Go 结构；代码内 TODO 记录 "同类型 component 只能出现一次" 规则未实现 |
| 11 | Requested QoS flow descriptions | 79 | `ReqQosFlowDescs *ie.QosFlowDescs` | STRUCTURAL | QFI/op/E bit/参数结构 |
| 12 | Mapped EPS bearer contexts | 75 | `MappedEPSBearerCtxs *ie.MappedEPSBearerCtxs`（`Contents []byte`） | OPAQUE | 整个 value 透传，未解析 EBI/operation/E bit/EPS parameter list |
| 13 | ePCO | 7B | `ExtendedProtCfgOpts *ie.ExtendedProtCfgOpts` | PARTIAL | 有 typed subset（IPv4 MTU、DNS、P-CSCF、3GPP PS data off 等），但 protocol/container list 不是完整通用模型 |
| 14 | Port management information container | 74 | `PortMgmtInfoCntr *ie.PortMgmtInfoCntr`（`PmicCntr []byte`） | OPAQUE | 按规范该容器内容由 TS 24.539 定义，因此 delegation 合理；但 24.501 容器本身未建模 |
| 15 | IP header compression configuration | 66 | `IPHdrCompressionCfg *ie.IPHdrCompressionCfg` | STRUCTURAL | ROHC profile bits、MAX_CID、additional params |
| 16 | Ethernet header compression configuration | 1F | `EthHdrCompressionCfg *ie.EthHdrCompressionCfg`（空 struct） | NOT_IMPLEMENTED | `UnmarshalBinary` 返回 `IEToDo` |
| 17 | Requested MBS container | 70 | `ReqMBSCntr *ie.ReqMBSCntr`（占位 uint8 字段） | NOT_IMPLEMENTED | 解码返回 `IEToDo` |
| 18 | Service-level-AA container | 72 | `SvcLvlAACntr *ie.SvcLvlAACntr`（空 struct） | NOT_IMPLEMENTED | 解码返回 `IEToDo` |
| 19 | Non-3GPP delay budget | 73 | 无 | ABSENT | struct 与 IE 包都没有该 IE |
| 20 | URSP rule enforcement reports | 36 | 无 | ABSENT | 同上 |
| 21 | Non-3GPP device information | 7C | 无 | ABSENT | 同上 |

## 3. Maximum number of supported packet filters 的编码缺陷（新增）

Free5GC NAS v1.3.1 对该 IE 同时存在解码和编码缺陷；此前只记录了 Decode 侧。

- 源码：`github.com/free5gc/nas@v1.3.1/ie/maximum_number_of_supported_packet_filters.go`
  （字段 `MaxNumOfSupportedPktFilters uint8`）。
- **Decode**：`UnmarshalBinary` 调用 `Get3Bits86(b[0])`，即只取第一个 value
  octet 的 bits 8..6（3 bit），既不读第二个 value octet，也丢掉第一个 value
  octet 的 bits 5..1；结果最大为 7，无法表示规范值域 17..1024。
- **Encode**：`MarshalBinary` 返回 `make([]byte, 1)` 并只写 `Set3Bits86`，
  即只输出一个 value octet。TS 24.501 V19.6.2 table 9.11.4.9.1 要求两个 value
  octet：第一个 octet 的 8 bit 加第二个 octet 的 bits 8..6（共 11 bit），第二个
  octet 的 bits 5..1 为 spare。Free5GC 编码结果比规范少一个 octet，不能作为
  规范编码使用。
- 规范值 = `(value[0] << 3) | ((value[1] & 0xE0) >> 5)`；本 ProtoBuf schema 的
  `MaxNumberOfSupportedPacketFilters.maximum_number_of_supported_packet_filters`
  以 11-bit 元数据描述该字段，并以 `value_min: 17` / `value_max: 1024` 约束值域。

## 4. 复现命令

```powershell
$dir = "<go-module-cache>\github.com\free5gc\nas@v1.3.1"
Select-String -Path "$dir\message\pdu_session_modification_request.go" -Pattern 'type PDUSessModReq struct' -Context 0,20
Select-String -Path "$dir\ie\mapped_eps_bearer_contexts.go" -Pattern 'type MappedEPSBearerCtxs struct' -Context 0,5
Select-String -Path "$dir\ie\requested_mbs_container.go","$dir\ie\service_level_aa_container.go","$dir\ie\ethernet_header_compression_configuration.go" -Pattern 'IEToDo'
Select-String -Path "$dir\ie\5gsm_capability.go" -Pattern 'type Capability5GSM struct' -Context 0,8
Select-String -Path "$dir\ie\maximum_number_of_supported_packet_filters.go" -Pattern 'func \(i \*MaxNumOfSupportedPktFilters\) (UnmarshalBinary|MarshalBinary)' -Context 0,6
```

（本轮实际执行路径：本机 Go module cache
`<module-cache>\github.com\free5gc\nas@v1.3.1`，模块版本固定为 v1.3.1；该缓存属本机环境，
不在本仓库内，复现时按 go.mod 中的版本拉取同一版本即可。）

## 5. 对 CA Codec 的含义

- 现有 Provider 3.0.0 的 12 消息 5GSM 生命周期切片以其底层 Free5GC 实现能力为界；
  `MappedEPSBearerCtxs`、`PortMgmtInfoCntr`、MBS、Service-level-AA、Ethernet header compression
  等 IE 的结构化能力并不能由 Free5GC struct 直接提供。
- 如果目标是"完整 5GSM 生命周期 Codec"，则需要在本 schema 基础上生成自己的 IE
  codec，或在 Provider 内部对 Free5GC 结果做二次投影；本轮只验证 schema 一侧，
  不设计 Provider 迁移。
- Free5GC 的三处 Rel-19 缺口（73/36/7C）在真实 Rel-19 网络/UE 场景下会成为
  "未知 IE 跳过"而不是解析失败；Codec 必须能把它归入 unknown IE 并保留原始字节，
  这也验证了 `unknown_information_elements` 设计的必要性。
