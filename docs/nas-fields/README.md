# NAS 字段字典

dictionary.tsv 从 be93b0e 的五个 NAS 消息和 IE 源文件提取。每行是一个声明，主键为消息类型与字段名。source 表示 nas_<source>.proto。编号是 Protobuf 编号，不是 IEI。章节和位宽是源码声明，缺失时章节回退到外层声明，横线表示没有显式值。它是实现清单，不是独立抽取的标准全文。更新时须复核对应条款及上游用例，不要用自动重建掩盖字段漂移。

wireshark.json 按顶层消息限定 Wireshark 4.6.7 的 nas-5gs.* 字段与 Protobuf 路径。[] 表示按顺序逐项对应。键名是分析器缩写而非协议正式名称。CI 校验声明集合、编号、类型、重复性、命名格式和嵌套路径。字段语义另用 nas-codec 中真实报文核对。没有匹配样本的路径不计通过。

## 待审名称
- FiveGsRegistrationType.for 表示 Follow-on request。Python 保留字，现有访问须使用 getattr(obj, "for")。建议评审 follow_on_request。
- FiveGsIdentityType.type_ofidentity 的词边界不清晰。建议评审 type_of_identity。
- ControlPlaneServiceType.control_plane_service_typevalue 与 service_type_value 分词不一致，建议评审 control_plane_service_type_value。
- 三项均保留现有接口。改名涉及生成类、JSON、条件规则、路径和下游使用者，即使编号不变也须独立评审。

## 外部名称复核
external.tsv 将 301 个消息限定路径与 TShark 4.6.7 的 -G fields 注册名及显示名配对，按 nas-5gs. 前缀筛选。显示名便于人工复核，不是 3GPP 原文。5G-IA4 的实际注册键为 nas-5gs.mm.5g_128_ia4，不可按其他位推算。CI 同步核对外部清单与机器映射。实际样本对照见 odango-chan/nas-codec#124。
