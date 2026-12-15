from nascodec.v1 import nas_options_pb2 as _nas_options_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class FiveGmmCapability(_message.Message):
    __slots__ = ("s1_mode", "ho_attach", "lpp", "restrict_ec", "five_g_cp_cio_t", "n3_data", "five_g_iphc_cp_cio_t", "sgc", "five_gs_rvcc", "five_g_up_cio_t", "v2_x_uu", "v2_xcepc5", "v2_xcnpc5", "five_g_lcs", "nssaa", "racs", "cag", "wusa", "multiple_up", "five_g_ehc_cp_cio_t", "er_nssai", "n_5_g_pro_se_dd", "n_5_g_pro_se_dc", "n_5_g_pro_se_l2relay", "n_5_g_pro_se_l3relay", "n_5_g_pro_se_l2rmt", "n_5_g_pro_se_l3rmt", "nr_pssi", "ncr", "piv", "rpr", "pr", "nssrg", "mint", "event_notification", "ssnpnsi", "ex_cag", "nsag", "uas", "mpsiu", "rcmap", "rcman", "esi", "eci", "rantiming", "ladn_ds", "nsr", "sbts", "a2_xepc5", "a2_xnpc5", "un_per", "sbns", "rslps", "n_5_g_pro_se_l2_u2_u_relay", "n_5_g_pro_se_l3_u2_u_relay", "n_5_g_pro_se_l2end", "n_5_g_pro_se_l3end", "rslp", "pns", "lcs_upp", "supl", "temp_ns", "slvi", "a2_x_uu", "mcsiu", "nvl_satnr", "rslpl", "nsuc", "rslpvu", "rslppu", "atuc", "lp_wuspsai_si", "ophpae", "n_5_g_pro_se_mci", "mlcsup", "n_5_g_pro_se_l3_imrelay", "n_5_g_pro_se_l2_imrelay", "mint_eps", "ef5_l", "lwd")
    S1_MODE_FIELD_NUMBER: _ClassVar[int]
    HO_ATTACH_FIELD_NUMBER: _ClassVar[int]
    LPP_FIELD_NUMBER: _ClassVar[int]
    RESTRICT_EC_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_CP_CIO_T_FIELD_NUMBER: _ClassVar[int]
    N3_DATA_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_IPHC_CP_CIO_T_FIELD_NUMBER: _ClassVar[int]
    SGC_FIELD_NUMBER: _ClassVar[int]
    FIVE_GS_RVCC_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_UP_CIO_T_FIELD_NUMBER: _ClassVar[int]
    V2_X_UU_FIELD_NUMBER: _ClassVar[int]
    V2_XCEPC5_FIELD_NUMBER: _ClassVar[int]
    V2_XCNPC5_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_LCS_FIELD_NUMBER: _ClassVar[int]
    NSSAA_FIELD_NUMBER: _ClassVar[int]
    RACS_FIELD_NUMBER: _ClassVar[int]
    CAG_FIELD_NUMBER: _ClassVar[int]
    WUSA_FIELD_NUMBER: _ClassVar[int]
    MULTIPLE_UP_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_EHC_CP_CIO_T_FIELD_NUMBER: _ClassVar[int]
    ER_NSSAI_FIELD_NUMBER: _ClassVar[int]
    N_5_G_PRO_SE_DD_FIELD_NUMBER: _ClassVar[int]
    N_5_G_PRO_SE_DC_FIELD_NUMBER: _ClassVar[int]
    N_5_G_PRO_SE_L2RELAY_FIELD_NUMBER: _ClassVar[int]
    N_5_G_PRO_SE_L3RELAY_FIELD_NUMBER: _ClassVar[int]
    N_5_G_PRO_SE_L2RMT_FIELD_NUMBER: _ClassVar[int]
    N_5_G_PRO_SE_L3RMT_FIELD_NUMBER: _ClassVar[int]
    NR_PSSI_FIELD_NUMBER: _ClassVar[int]
    NCR_FIELD_NUMBER: _ClassVar[int]
    PIV_FIELD_NUMBER: _ClassVar[int]
    RPR_FIELD_NUMBER: _ClassVar[int]
    PR_FIELD_NUMBER: _ClassVar[int]
    NSSRG_FIELD_NUMBER: _ClassVar[int]
    MINT_FIELD_NUMBER: _ClassVar[int]
    EVENT_NOTIFICATION_FIELD_NUMBER: _ClassVar[int]
    SSNPNSI_FIELD_NUMBER: _ClassVar[int]
    EX_CAG_FIELD_NUMBER: _ClassVar[int]
    NSAG_FIELD_NUMBER: _ClassVar[int]
    UAS_FIELD_NUMBER: _ClassVar[int]
    MPSIU_FIELD_NUMBER: _ClassVar[int]
    RCMAP_FIELD_NUMBER: _ClassVar[int]
    RCMAN_FIELD_NUMBER: _ClassVar[int]
    ESI_FIELD_NUMBER: _ClassVar[int]
    ECI_FIELD_NUMBER: _ClassVar[int]
    RANTIMING_FIELD_NUMBER: _ClassVar[int]
    LADN_DS_FIELD_NUMBER: _ClassVar[int]
    NSR_FIELD_NUMBER: _ClassVar[int]
    SBTS_FIELD_NUMBER: _ClassVar[int]
    A2_XEPC5_FIELD_NUMBER: _ClassVar[int]
    A2_XNPC5_FIELD_NUMBER: _ClassVar[int]
    UN_PER_FIELD_NUMBER: _ClassVar[int]
    SBNS_FIELD_NUMBER: _ClassVar[int]
    RSLPS_FIELD_NUMBER: _ClassVar[int]
    N_5_G_PRO_SE_L2_U2_U_RELAY_FIELD_NUMBER: _ClassVar[int]
    N_5_G_PRO_SE_L3_U2_U_RELAY_FIELD_NUMBER: _ClassVar[int]
    N_5_G_PRO_SE_L2END_FIELD_NUMBER: _ClassVar[int]
    N_5_G_PRO_SE_L3END_FIELD_NUMBER: _ClassVar[int]
    RSLP_FIELD_NUMBER: _ClassVar[int]
    PNS_FIELD_NUMBER: _ClassVar[int]
    LCS_UPP_FIELD_NUMBER: _ClassVar[int]
    SUPL_FIELD_NUMBER: _ClassVar[int]
    TEMP_NS_FIELD_NUMBER: _ClassVar[int]
    SLVI_FIELD_NUMBER: _ClassVar[int]
    A2_X_UU_FIELD_NUMBER: _ClassVar[int]
    MCSIU_FIELD_NUMBER: _ClassVar[int]
    NVL_SATNR_FIELD_NUMBER: _ClassVar[int]
    RSLPL_FIELD_NUMBER: _ClassVar[int]
    NSUC_FIELD_NUMBER: _ClassVar[int]
    RSLPVU_FIELD_NUMBER: _ClassVar[int]
    RSLPPU_FIELD_NUMBER: _ClassVar[int]
    ATUC_FIELD_NUMBER: _ClassVar[int]
    LP_WUSPSAI_SI_FIELD_NUMBER: _ClassVar[int]
    OPHPAE_FIELD_NUMBER: _ClassVar[int]
    N_5_G_PRO_SE_MCI_FIELD_NUMBER: _ClassVar[int]
    MLCSUP_FIELD_NUMBER: _ClassVar[int]
    N_5_G_PRO_SE_L3_IMRELAY_FIELD_NUMBER: _ClassVar[int]
    N_5_G_PRO_SE_L2_IMRELAY_FIELD_NUMBER: _ClassVar[int]
    MINT_EPS_FIELD_NUMBER: _ClassVar[int]
    EF5_L_FIELD_NUMBER: _ClassVar[int]
    LWD_FIELD_NUMBER: _ClassVar[int]
    s1_mode: bool
    ho_attach: bool
    lpp: bool
    restrict_ec: bool
    five_g_cp_cio_t: bool
    n3_data: bool
    five_g_iphc_cp_cio_t: bool
    sgc: bool
    five_gs_rvcc: bool
    five_g_up_cio_t: bool
    v2_x_uu: bool
    v2_xcepc5: bool
    v2_xcnpc5: bool
    five_g_lcs: bool
    nssaa: bool
    racs: bool
    cag: bool
    wusa: bool
    multiple_up: bool
    five_g_ehc_cp_cio_t: bool
    er_nssai: bool
    n_5_g_pro_se_dd: bool
    n_5_g_pro_se_dc: bool
    n_5_g_pro_se_l2relay: bool
    n_5_g_pro_se_l3relay: bool
    n_5_g_pro_se_l2rmt: bool
    n_5_g_pro_se_l3rmt: bool
    nr_pssi: bool
    ncr: bool
    piv: bool
    rpr: bool
    pr: bool
    nssrg: bool
    mint: bool
    event_notification: bool
    ssnpnsi: bool
    ex_cag: bool
    nsag: bool
    uas: bool
    mpsiu: bool
    rcmap: bool
    rcman: bool
    esi: bool
    eci: bool
    rantiming: bool
    ladn_ds: bool
    nsr: bool
    sbts: bool
    a2_xepc5: bool
    a2_xnpc5: bool
    un_per: bool
    sbns: bool
    rslps: bool
    n_5_g_pro_se_l2_u2_u_relay: bool
    n_5_g_pro_se_l3_u2_u_relay: bool
    n_5_g_pro_se_l2end: bool
    n_5_g_pro_se_l3end: bool
    rslp: bool
    pns: bool
    lcs_upp: bool
    supl: bool
    temp_ns: bool
    slvi: bool
    a2_x_uu: bool
    mcsiu: bool
    nvl_satnr: bool
    rslpl: bool
    nsuc: bool
    rslpvu: bool
    rslppu: bool
    atuc: bool
    lp_wuspsai_si: bool
    ophpae: bool
    n_5_g_pro_se_mci: bool
    mlcsup: bool
    n_5_g_pro_se_l3_imrelay: bool
    n_5_g_pro_se_l2_imrelay: bool
    mint_eps: bool
    ef5_l: bool
    lwd: bool
    def __init__(self, s1_mode: _Optional[bool] = ..., ho_attach: _Optional[bool] = ..., lpp: _Optional[bool] = ..., restrict_ec: _Optional[bool] = ..., five_g_cp_cio_t: _Optional[bool] = ..., n3_data: _Optional[bool] = ..., five_g_iphc_cp_cio_t: _Optional[bool] = ..., sgc: _Optional[bool] = ..., five_gs_rvcc: _Optional[bool] = ..., five_g_up_cio_t: _Optional[bool] = ..., v2_x_uu: _Optional[bool] = ..., v2_xcepc5: _Optional[bool] = ..., v2_xcnpc5: _Optional[bool] = ..., five_g_lcs: _Optional[bool] = ..., nssaa: _Optional[bool] = ..., racs: _Optional[bool] = ..., cag: _Optional[bool] = ..., wusa: _Optional[bool] = ..., multiple_up: _Optional[bool] = ..., five_g_ehc_cp_cio_t: _Optional[bool] = ..., er_nssai: _Optional[bool] = ..., n_5_g_pro_se_dd: _Optional[bool] = ..., n_5_g_pro_se_dc: _Optional[bool] = ..., n_5_g_pro_se_l2relay: _Optional[bool] = ..., n_5_g_pro_se_l3relay: _Optional[bool] = ..., n_5_g_pro_se_l2rmt: _Optional[bool] = ..., n_5_g_pro_se_l3rmt: _Optional[bool] = ..., nr_pssi: _Optional[bool] = ..., ncr: _Optional[bool] = ..., piv: _Optional[bool] = ..., rpr: _Optional[bool] = ..., pr: _Optional[bool] = ..., nssrg: _Optional[bool] = ..., mint: _Optional[bool] = ..., event_notification: _Optional[bool] = ..., ssnpnsi: _Optional[bool] = ..., ex_cag: _Optional[bool] = ..., nsag: _Optional[bool] = ..., uas: _Optional[bool] = ..., mpsiu: _Optional[bool] = ..., rcmap: _Optional[bool] = ..., rcman: _Optional[bool] = ..., esi: _Optional[bool] = ..., eci: _Optional[bool] = ..., rantiming: _Optional[bool] = ..., ladn_ds: _Optional[bool] = ..., nsr: _Optional[bool] = ..., sbts: _Optional[bool] = ..., a2_xepc5: _Optional[bool] = ..., a2_xnpc5: _Optional[bool] = ..., un_per: _Optional[bool] = ..., sbns: _Optional[bool] = ..., rslps: _Optional[bool] = ..., n_5_g_pro_se_l2_u2_u_relay: _Optional[bool] = ..., n_5_g_pro_se_l3_u2_u_relay: _Optional[bool] = ..., n_5_g_pro_se_l2end: _Optional[bool] = ..., n_5_g_pro_se_l3end: _Optional[bool] = ..., rslp: _Optional[bool] = ..., pns: _Optional[bool] = ..., lcs_upp: _Optional[bool] = ..., supl: _Optional[bool] = ..., temp_ns: _Optional[bool] = ..., slvi: _Optional[bool] = ..., a2_x_uu: _Optional[bool] = ..., mcsiu: _Optional[bool] = ..., nvl_satnr: _Optional[bool] = ..., rslpl: _Optional[bool] = ..., nsuc: _Optional[bool] = ..., rslpvu: _Optional[bool] = ..., rslppu: _Optional[bool] = ..., atuc: _Optional[bool] = ..., lp_wuspsai_si: _Optional[bool] = ..., ophpae: _Optional[bool] = ..., n_5_g_pro_se_mci: _Optional[bool] = ..., mlcsup: _Optional[bool] = ..., n_5_g_pro_se_l3_imrelay: _Optional[bool] = ..., n_5_g_pro_se_l2_imrelay: _Optional[bool] = ..., mint_eps: _Optional[bool] = ..., ef5_l: _Optional[bool] = ..., lwd: _Optional[bool] = ...) -> None: ...

class FiveGmmCause(_message.Message):
    __slots__ = ("cause_value",)
    CAUSE_VALUE_FIELD_NUMBER: _ClassVar[int]
    cause_value: int
    def __init__(self, cause_value: _Optional[int] = ...) -> None: ...

class FiveGsDrxParameters(_message.Message):
    __slots__ = ("drx_value",)
    DRX_VALUE_FIELD_NUMBER: _ClassVar[int]
    drx_value: int
    def __init__(self, drx_value: _Optional[int] = ...) -> None: ...

class FiveGsIdentityType(_message.Message):
    __slots__ = ("type_ofidentity",)
    TYPE_OFIDENTITY_FIELD_NUMBER: _ClassVar[int]
    type_ofidentity: int
    def __init__(self, type_ofidentity: _Optional[int] = ...) -> None: ...

class FiveGsMobileIdentity(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class FiveGsNetworkFeatureSupport(_message.Message):
    __slots__ = ("ims_vo_ps_3_gpp", "ims_vo_ps_n3_gpp", "emc", "emf", "iwk_n26", "mpsi", "emcn3", "mcsi", "restrict_ec", "five_g_cp_cio_t", "n3_data", "five_g_iphc_cp_cio_t", "five_g_up_cio_t", "five_g_lcs", "ats_ind", "five_g_ehc_cp_cio_t", "ncr", "piv", "rpr", "pr", "un_per", "naps", "lcs_upp", "supl", "rslp", "mlcsup", "ef5_l")
    IMS_VO_PS_3_GPP_FIELD_NUMBER: _ClassVar[int]
    IMS_VO_PS_N3_GPP_FIELD_NUMBER: _ClassVar[int]
    EMC_FIELD_NUMBER: _ClassVar[int]
    EMF_FIELD_NUMBER: _ClassVar[int]
    IWK_N26_FIELD_NUMBER: _ClassVar[int]
    MPSI_FIELD_NUMBER: _ClassVar[int]
    EMCN3_FIELD_NUMBER: _ClassVar[int]
    MCSI_FIELD_NUMBER: _ClassVar[int]
    RESTRICT_EC_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_CP_CIO_T_FIELD_NUMBER: _ClassVar[int]
    N3_DATA_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_IPHC_CP_CIO_T_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_UP_CIO_T_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_LCS_FIELD_NUMBER: _ClassVar[int]
    ATS_IND_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_EHC_CP_CIO_T_FIELD_NUMBER: _ClassVar[int]
    NCR_FIELD_NUMBER: _ClassVar[int]
    PIV_FIELD_NUMBER: _ClassVar[int]
    RPR_FIELD_NUMBER: _ClassVar[int]
    PR_FIELD_NUMBER: _ClassVar[int]
    UN_PER_FIELD_NUMBER: _ClassVar[int]
    NAPS_FIELD_NUMBER: _ClassVar[int]
    LCS_UPP_FIELD_NUMBER: _ClassVar[int]
    SUPL_FIELD_NUMBER: _ClassVar[int]
    RSLP_FIELD_NUMBER: _ClassVar[int]
    MLCSUP_FIELD_NUMBER: _ClassVar[int]
    EF5_L_FIELD_NUMBER: _ClassVar[int]
    ims_vo_ps_3_gpp: bool
    ims_vo_ps_n3_gpp: bool
    emc: int
    emf: int
    iwk_n26: bool
    mpsi: bool
    emcn3: bool
    mcsi: bool
    restrict_ec: int
    five_g_cp_cio_t: bool
    n3_data: bool
    five_g_iphc_cp_cio_t: bool
    five_g_up_cio_t: bool
    five_g_lcs: bool
    ats_ind: bool
    five_g_ehc_cp_cio_t: bool
    ncr: bool
    piv: bool
    rpr: bool
    pr: bool
    un_per: bool
    naps: bool
    lcs_upp: bool
    supl: bool
    rslp: bool
    mlcsup: bool
    ef5_l: bool
    def __init__(self, ims_vo_ps_3_gpp: _Optional[bool] = ..., ims_vo_ps_n3_gpp: _Optional[bool] = ..., emc: _Optional[int] = ..., emf: _Optional[int] = ..., iwk_n26: _Optional[bool] = ..., mpsi: _Optional[bool] = ..., emcn3: _Optional[bool] = ..., mcsi: _Optional[bool] = ..., restrict_ec: _Optional[int] = ..., five_g_cp_cio_t: _Optional[bool] = ..., n3_data: _Optional[bool] = ..., five_g_iphc_cp_cio_t: _Optional[bool] = ..., five_g_up_cio_t: _Optional[bool] = ..., five_g_lcs: _Optional[bool] = ..., ats_ind: _Optional[bool] = ..., five_g_ehc_cp_cio_t: _Optional[bool] = ..., ncr: _Optional[bool] = ..., piv: _Optional[bool] = ..., rpr: _Optional[bool] = ..., pr: _Optional[bool] = ..., un_per: _Optional[bool] = ..., naps: _Optional[bool] = ..., lcs_upp: _Optional[bool] = ..., supl: _Optional[bool] = ..., rslp: _Optional[bool] = ..., mlcsup: _Optional[bool] = ..., ef5_l: _Optional[bool] = ...) -> None: ...

class FiveGsRegistrationResult(_message.Message):
    __slots__ = ("five_gs_registration_result_value", "sms_allowed", "nssaa_performed", "emergency_registered", "disaster_roaming_registration_result_value")
    FIVE_GS_REGISTRATION_RESULT_VALUE_FIELD_NUMBER: _ClassVar[int]
    SMS_ALLOWED_FIELD_NUMBER: _ClassVar[int]
    NSSAA_PERFORMED_FIELD_NUMBER: _ClassVar[int]
    EMERGENCY_REGISTERED_FIELD_NUMBER: _ClassVar[int]
    DISASTER_ROAMING_REGISTRATION_RESULT_VALUE_FIELD_NUMBER: _ClassVar[int]
    five_gs_registration_result_value: int
    sms_allowed: bool
    nssaa_performed: bool
    emergency_registered: bool
    disaster_roaming_registration_result_value: bool
    def __init__(self, five_gs_registration_result_value: _Optional[int] = ..., sms_allowed: _Optional[bool] = ..., nssaa_performed: _Optional[bool] = ..., emergency_registered: _Optional[bool] = ..., disaster_roaming_registration_result_value: _Optional[bool] = ...) -> None: ...

class FiveGsRegistrationType(_message.Message):
    __slots__ = ("five_gs_registration_type_value",)
    FIVE_GS_REGISTRATION_TYPE_VALUE_FIELD_NUMBER: _ClassVar[int]
    FOR_FIELD_NUMBER: _ClassVar[int]
    five_gs_registration_type_value: int
    def __init__(self, five_gs_registration_type_value: _Optional[int] = ..., **kwargs) -> None: ...

class FiveGsTrackingAreaIdentity(_message.Message):
    __slots__ = ("mcc_digit_1", "mcc_digit_2", "mcc_digit_3", "mnc_digit_3", "mnc_digit_1", "mnc_digit_2", "tac")
    MCC_DIGIT_1_FIELD_NUMBER: _ClassVar[int]
    MCC_DIGIT_2_FIELD_NUMBER: _ClassVar[int]
    MCC_DIGIT_3_FIELD_NUMBER: _ClassVar[int]
    MNC_DIGIT_3_FIELD_NUMBER: _ClassVar[int]
    MNC_DIGIT_1_FIELD_NUMBER: _ClassVar[int]
    MNC_DIGIT_2_FIELD_NUMBER: _ClassVar[int]
    TAC_FIELD_NUMBER: _ClassVar[int]
    mcc_digit_1: int
    mcc_digit_2: int
    mcc_digit_3: int
    mnc_digit_3: int
    mnc_digit_1: int
    mnc_digit_2: int
    tac: int
    def __init__(self, mcc_digit_1: _Optional[int] = ..., mcc_digit_2: _Optional[int] = ..., mcc_digit_3: _Optional[int] = ..., mnc_digit_3: _Optional[int] = ..., mnc_digit_1: _Optional[int] = ..., mnc_digit_2: _Optional[int] = ..., tac: _Optional[int] = ...) -> None: ...

class FiveGsTrackingAreaIdentityList(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class FiveGsUpdateType(_message.Message):
    __slots__ = ("sms_requested", "ng_ran_rcu", "five_gs_pnb_cio_t", "eps_pnb_cio_t")
    SMS_REQUESTED_FIELD_NUMBER: _ClassVar[int]
    NG_RAN_RCU_FIELD_NUMBER: _ClassVar[int]
    FIVE_GS_PNB_CIO_T_FIELD_NUMBER: _ClassVar[int]
    EPS_PNB_CIO_T_FIELD_NUMBER: _ClassVar[int]
    sms_requested: bool
    ng_ran_rcu: bool
    five_gs_pnb_cio_t: int
    eps_pnb_cio_t: int
    def __init__(self, sms_requested: _Optional[bool] = ..., ng_ran_rcu: _Optional[bool] = ..., five_gs_pnb_cio_t: _Optional[int] = ..., eps_pnb_cio_t: _Optional[int] = ...) -> None: ...

class Abba(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class Additional5gSecurityInformation(_message.Message):
    __slots__ = ("hdp", "rinmr")
    HDP_FIELD_NUMBER: _ClassVar[int]
    RINMR_FIELD_NUMBER: _ClassVar[int]
    hdp: bool
    rinmr: bool
    def __init__(self, hdp: _Optional[bool] = ..., rinmr: _Optional[bool] = ...) -> None: ...

class AdditionalInformationRequested(_message.Message):
    __slots__ = ("cipher_key",)
    CIPHER_KEY_FIELD_NUMBER: _ClassVar[int]
    cipher_key: bool
    def __init__(self, cipher_key: _Optional[bool] = ...) -> None: ...

class AllowedPduSessionStatus(_message.Message):
    __slots__ = ("psi_0", "psi_1", "psi_2", "psi_3", "psi_4", "psi_5", "psi_6", "psi_7", "psi_8", "psi_9", "psi_10", "psi_11", "psi_12", "psi_13", "psi_14", "psi_15")
    PSI_0_FIELD_NUMBER: _ClassVar[int]
    PSI_1_FIELD_NUMBER: _ClassVar[int]
    PSI_2_FIELD_NUMBER: _ClassVar[int]
    PSI_3_FIELD_NUMBER: _ClassVar[int]
    PSI_4_FIELD_NUMBER: _ClassVar[int]
    PSI_5_FIELD_NUMBER: _ClassVar[int]
    PSI_6_FIELD_NUMBER: _ClassVar[int]
    PSI_7_FIELD_NUMBER: _ClassVar[int]
    PSI_8_FIELD_NUMBER: _ClassVar[int]
    PSI_9_FIELD_NUMBER: _ClassVar[int]
    PSI_10_FIELD_NUMBER: _ClassVar[int]
    PSI_11_FIELD_NUMBER: _ClassVar[int]
    PSI_12_FIELD_NUMBER: _ClassVar[int]
    PSI_13_FIELD_NUMBER: _ClassVar[int]
    PSI_14_FIELD_NUMBER: _ClassVar[int]
    PSI_15_FIELD_NUMBER: _ClassVar[int]
    psi_0: bool
    psi_1: bool
    psi_2: bool
    psi_3: bool
    psi_4: bool
    psi_5: bool
    psi_6: bool
    psi_7: bool
    psi_8: bool
    psi_9: bool
    psi_10: bool
    psi_11: bool
    psi_12: bool
    psi_13: bool
    psi_14: bool
    psi_15: bool
    def __init__(self, psi_0: _Optional[bool] = ..., psi_1: _Optional[bool] = ..., psi_2: _Optional[bool] = ..., psi_3: _Optional[bool] = ..., psi_4: _Optional[bool] = ..., psi_5: _Optional[bool] = ..., psi_6: _Optional[bool] = ..., psi_7: _Optional[bool] = ..., psi_8: _Optional[bool] = ..., psi_9: _Optional[bool] = ..., psi_10: _Optional[bool] = ..., psi_11: _Optional[bool] = ..., psi_12: _Optional[bool] = ..., psi_13: _Optional[bool] = ..., psi_14: _Optional[bool] = ..., psi_15: _Optional[bool] = ...) -> None: ...

class AuthenticationFailureParameter(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class AuthenticationParameterAutn(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class AuthenticationParameterRand(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class AuthenticationResponseParameter(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class ConfigurationUpdateIndication(_message.Message):
    __slots__ = ("ack", "red")
    ACK_FIELD_NUMBER: _ClassVar[int]
    RED_FIELD_NUMBER: _ClassVar[int]
    ack: bool
    red: bool
    def __init__(self, ack: _Optional[bool] = ..., red: _Optional[bool] = ...) -> None: ...

class CagInformationList(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class CiotSmallDataContainer(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class CipheringKeyData(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class ControlPlaneServiceType(_message.Message):
    __slots__ = ("control_plane_service_typevalue",)
    CONTROL_PLANE_SERVICE_TYPEVALUE_FIELD_NUMBER: _ClassVar[int]
    control_plane_service_typevalue: int
    def __init__(self, control_plane_service_typevalue: _Optional[int] = ...) -> None: ...

class DaylightSavingTime(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class DeRegistrationType(_message.Message):
    __slots__ = ("access_type", "re_registration_required", "switchoff")
    ACCESS_TYPE_FIELD_NUMBER: _ClassVar[int]
    RE_REGISTRATION_REQUIRED_FIELD_NUMBER: _ClassVar[int]
    SWITCHOFF_FIELD_NUMBER: _ClassVar[int]
    access_type: int
    re_registration_required: bool
    switchoff: bool
    def __init__(self, access_type: _Optional[int] = ..., re_registration_required: _Optional[bool] = ..., switchoff: _Optional[bool] = ...) -> None: ...

class EmergencyNumberList(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class EpsBearerContextStatus(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class EpsNasMessageContainer(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class EpsNasSecurityAlgorithms(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class ExtendedEmergencyNumberList(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class ExtendedDrxParameters(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class ImeisvRequest(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class LadnIndication(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class LadnInformation(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class MicoIndication(_message.Message):
    __slots__ = ("raai", "sprti")
    RAAI_FIELD_NUMBER: _ClassVar[int]
    SPRTI_FIELD_NUMBER: _ClassVar[int]
    raai: bool
    sprti: bool
    def __init__(self, raai: _Optional[bool] = ..., sprti: _Optional[bool] = ...) -> None: ...

class MaPduSessionInformation(_message.Message):
    __slots__ = ("ma_pdu_session_information_value",)
    MA_PDU_SESSION_INFORMATION_VALUE_FIELD_NUMBER: _ClassVar[int]
    ma_pdu_session_information_value: int
    def __init__(self, ma_pdu_session_information_value: _Optional[int] = ...) -> None: ...

class MappedNssai(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class MobileStationClassmark2(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class NasKeySetIdentifier(_message.Message):
    __slots__ = ("nas_key_set_identifier", "tsc")
    NAS_KEY_SET_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    TSC_FIELD_NUMBER: _ClassVar[int]
    nas_key_set_identifier: int
    tsc: bool
    def __init__(self, nas_key_set_identifier: _Optional[int] = ..., tsc: _Optional[bool] = ...) -> None: ...

class NasMessageContainer(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class NasSecurityAlgorithms(_message.Message):
    __slots__ = ("type_of_integrity_protection_algorithm", "type_of_ciphering_algorithm")
    TYPE_OF_INTEGRITY_PROTECTION_ALGORITHM_FIELD_NUMBER: _ClassVar[int]
    TYPE_OF_CIPHERING_ALGORITHM_FIELD_NUMBER: _ClassVar[int]
    type_of_integrity_protection_algorithm: int
    type_of_ciphering_algorithm: int
    def __init__(self, type_of_integrity_protection_algorithm: _Optional[int] = ..., type_of_ciphering_algorithm: _Optional[int] = ...) -> None: ...

class NetworkName(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class NetworkSlicingIndication(_message.Message):
    __slots__ = ("nssci", "dcni")
    NSSCI_FIELD_NUMBER: _ClassVar[int]
    DCNI_FIELD_NUMBER: _ClassVar[int]
    nssci: bool
    dcni: bool
    def __init__(self, nssci: _Optional[bool] = ..., dcni: _Optional[bool] = ...) -> None: ...

class Non3gppNwProvidedPolicies(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class Nssai(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class NssaiInclusionMode(_message.Message):
    __slots__ = ("nssai_inclusion_mode",)
    NSSAI_INCLUSION_MODE_FIELD_NUMBER: _ClassVar[int]
    nssai_inclusion_mode: int
    def __init__(self, nssai_inclusion_mode: _Optional[int] = ...) -> None: ...

class OperatorDefinedAccessCategoryDefinitions(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class PayloadContainer(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class PayloadContainerType(_message.Message):
    __slots__ = ("payload_container_type_value",)
    PAYLOAD_CONTAINER_TYPE_VALUE_FIELD_NUMBER: _ClassVar[int]
    payload_container_type_value: int
    def __init__(self, payload_container_type_value: _Optional[int] = ...) -> None: ...

class PduSessionIdentity2(_message.Message):
    __slots__ = ("pdu_session_identity_2_value",)
    PDU_SESSION_IDENTITY_2_VALUE_FIELD_NUMBER: _ClassVar[int]
    pdu_session_identity_2_value: int
    def __init__(self, pdu_session_identity_2_value: _Optional[int] = ...) -> None: ...

class PduSessionReactivationResult(_message.Message):
    __slots__ = ("psi_0", "psi_1", "psi_2", "psi_3", "psi_4", "psi_5", "psi_6", "psi_7", "psi_8", "psi_9", "psi_10", "psi_11", "psi_12", "psi_13", "psi_14", "psi_15")
    PSI_0_FIELD_NUMBER: _ClassVar[int]
    PSI_1_FIELD_NUMBER: _ClassVar[int]
    PSI_2_FIELD_NUMBER: _ClassVar[int]
    PSI_3_FIELD_NUMBER: _ClassVar[int]
    PSI_4_FIELD_NUMBER: _ClassVar[int]
    PSI_5_FIELD_NUMBER: _ClassVar[int]
    PSI_6_FIELD_NUMBER: _ClassVar[int]
    PSI_7_FIELD_NUMBER: _ClassVar[int]
    PSI_8_FIELD_NUMBER: _ClassVar[int]
    PSI_9_FIELD_NUMBER: _ClassVar[int]
    PSI_10_FIELD_NUMBER: _ClassVar[int]
    PSI_11_FIELD_NUMBER: _ClassVar[int]
    PSI_12_FIELD_NUMBER: _ClassVar[int]
    PSI_13_FIELD_NUMBER: _ClassVar[int]
    PSI_14_FIELD_NUMBER: _ClassVar[int]
    PSI_15_FIELD_NUMBER: _ClassVar[int]
    psi_0: bool
    psi_1: bool
    psi_2: bool
    psi_3: bool
    psi_4: bool
    psi_5: bool
    psi_6: bool
    psi_7: bool
    psi_8: bool
    psi_9: bool
    psi_10: bool
    psi_11: bool
    psi_12: bool
    psi_13: bool
    psi_14: bool
    psi_15: bool
    def __init__(self, psi_0: _Optional[bool] = ..., psi_1: _Optional[bool] = ..., psi_2: _Optional[bool] = ..., psi_3: _Optional[bool] = ..., psi_4: _Optional[bool] = ..., psi_5: _Optional[bool] = ..., psi_6: _Optional[bool] = ..., psi_7: _Optional[bool] = ..., psi_8: _Optional[bool] = ..., psi_9: _Optional[bool] = ..., psi_10: _Optional[bool] = ..., psi_11: _Optional[bool] = ..., psi_12: _Optional[bool] = ..., psi_13: _Optional[bool] = ..., psi_14: _Optional[bool] = ..., psi_15: _Optional[bool] = ...) -> None: ...

class PduSessionReactivationResultErrorCause(_message.Message):
    __slots__ = ("pdu_session_id", "cause_value", "pdu_session_id_2", "cause_value_2")
    PDU_SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    CAUSE_VALUE_FIELD_NUMBER: _ClassVar[int]
    PDU_SESSION_ID_2_FIELD_NUMBER: _ClassVar[int]
    CAUSE_VALUE_2_FIELD_NUMBER: _ClassVar[int]
    pdu_session_id: int
    cause_value: int
    pdu_session_id_2: int
    cause_value_2: int
    def __init__(self, pdu_session_id: _Optional[int] = ..., cause_value: _Optional[int] = ..., pdu_session_id_2: _Optional[int] = ..., cause_value_2: _Optional[int] = ...) -> None: ...

class PduSessionStatus(_message.Message):
    __slots__ = ("psi_0", "psi_1", "psi_2", "psi_3", "psi_4", "psi_5", "psi_6", "psi_7", "psi_8", "psi_9", "psi_10", "psi_11", "psi_12", "psi_13", "psi_14", "psi_15")
    PSI_0_FIELD_NUMBER: _ClassVar[int]
    PSI_1_FIELD_NUMBER: _ClassVar[int]
    PSI_2_FIELD_NUMBER: _ClassVar[int]
    PSI_3_FIELD_NUMBER: _ClassVar[int]
    PSI_4_FIELD_NUMBER: _ClassVar[int]
    PSI_5_FIELD_NUMBER: _ClassVar[int]
    PSI_6_FIELD_NUMBER: _ClassVar[int]
    PSI_7_FIELD_NUMBER: _ClassVar[int]
    PSI_8_FIELD_NUMBER: _ClassVar[int]
    PSI_9_FIELD_NUMBER: _ClassVar[int]
    PSI_10_FIELD_NUMBER: _ClassVar[int]
    PSI_11_FIELD_NUMBER: _ClassVar[int]
    PSI_12_FIELD_NUMBER: _ClassVar[int]
    PSI_13_FIELD_NUMBER: _ClassVar[int]
    PSI_14_FIELD_NUMBER: _ClassVar[int]
    PSI_15_FIELD_NUMBER: _ClassVar[int]
    psi_0: bool
    psi_1: bool
    psi_2: bool
    psi_3: bool
    psi_4: bool
    psi_5: bool
    psi_6: bool
    psi_7: bool
    psi_8: bool
    psi_9: bool
    psi_10: bool
    psi_11: bool
    psi_12: bool
    psi_13: bool
    psi_14: bool
    psi_15: bool
    def __init__(self, psi_0: _Optional[bool] = ..., psi_1: _Optional[bool] = ..., psi_2: _Optional[bool] = ..., psi_3: _Optional[bool] = ..., psi_4: _Optional[bool] = ..., psi_5: _Optional[bool] = ..., psi_6: _Optional[bool] = ..., psi_7: _Optional[bool] = ..., psi_8: _Optional[bool] = ..., psi_9: _Optional[bool] = ..., psi_10: _Optional[bool] = ..., psi_11: _Optional[bool] = ..., psi_12: _Optional[bool] = ..., psi_13: _Optional[bool] = ..., psi_14: _Optional[bool] = ..., psi_15: _Optional[bool] = ...) -> None: ...

class PlmnList(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class RejectedNssai(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class ReleaseAssistanceIndication(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class RequestType(_message.Message):
    __slots__ = ("request_type_value",)
    REQUEST_TYPE_VALUE_FIELD_NUMBER: _ClassVar[int]
    request_type_value: int
    def __init__(self, request_type_value: _Optional[int] = ...) -> None: ...

class S1UeNetworkCapability(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class S1UeSecurityCapability(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class ServiceAreaList(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class ServiceType(_message.Message):
    __slots__ = ("service_type_value",)
    SERVICE_TYPE_VALUE_FIELD_NUMBER: _ClassVar[int]
    service_type_value: int
    def __init__(self, service_type_value: _Optional[int] = ...) -> None: ...

class SmsIndication(_message.Message):
    __slots__ = ("sai",)
    SAI_FIELD_NUMBER: _ClassVar[int]
    sai: bool
    def __init__(self, sai: _Optional[bool] = ...) -> None: ...

class SorTransparentContainer(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class SupportedCodecList(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class TimeZone(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class TimeZoneAndTime(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class UeParametersUpdateTransparentContainer(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class UeSecurityCapability(_message.Message):
    __slots__ = ("five_g_ea7", "five_g_ea6", "five_g_ea5", "five_g_ea4", "n_128_five_g_ea3", "n_128_five_g_ea2", "n_128_five_g_ea1", "five_g_ea0", "five_g_ia7", "five_g_ia6", "five_g_ia5", "five_g_ia4", "n_128_five_g_ia3", "n_128_five_g_ia2", "n_128_five_g_ia1", "five_g_ia0", "eea7", "eea6", "eea5", "eea4", "n_128_eea3", "n_128_eea2", "n_128_eea1", "eea0", "eia7", "eia6", "eia5", "eia4", "n_128_eia3", "n_128_eia2", "n_128_eia1", "eia0")
    FIVE_G_EA7_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_EA6_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_EA5_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_EA4_FIELD_NUMBER: _ClassVar[int]
    N_128_FIVE_G_EA3_FIELD_NUMBER: _ClassVar[int]
    N_128_FIVE_G_EA2_FIELD_NUMBER: _ClassVar[int]
    N_128_FIVE_G_EA1_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_EA0_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_IA7_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_IA6_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_IA5_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_IA4_FIELD_NUMBER: _ClassVar[int]
    N_128_FIVE_G_IA3_FIELD_NUMBER: _ClassVar[int]
    N_128_FIVE_G_IA2_FIELD_NUMBER: _ClassVar[int]
    N_128_FIVE_G_IA1_FIELD_NUMBER: _ClassVar[int]
    FIVE_G_IA0_FIELD_NUMBER: _ClassVar[int]
    EEA7_FIELD_NUMBER: _ClassVar[int]
    EEA6_FIELD_NUMBER: _ClassVar[int]
    EEA5_FIELD_NUMBER: _ClassVar[int]
    EEA4_FIELD_NUMBER: _ClassVar[int]
    N_128_EEA3_FIELD_NUMBER: _ClassVar[int]
    N_128_EEA2_FIELD_NUMBER: _ClassVar[int]
    N_128_EEA1_FIELD_NUMBER: _ClassVar[int]
    EEA0_FIELD_NUMBER: _ClassVar[int]
    EIA7_FIELD_NUMBER: _ClassVar[int]
    EIA6_FIELD_NUMBER: _ClassVar[int]
    EIA5_FIELD_NUMBER: _ClassVar[int]
    EIA4_FIELD_NUMBER: _ClassVar[int]
    N_128_EIA3_FIELD_NUMBER: _ClassVar[int]
    N_128_EIA2_FIELD_NUMBER: _ClassVar[int]
    N_128_EIA1_FIELD_NUMBER: _ClassVar[int]
    EIA0_FIELD_NUMBER: _ClassVar[int]
    five_g_ea7: bool
    five_g_ea6: bool
    five_g_ea5: bool
    five_g_ea4: bool
    n_128_five_g_ea3: bool
    n_128_five_g_ea2: bool
    n_128_five_g_ea1: bool
    five_g_ea0: bool
    five_g_ia7: bool
    five_g_ia6: bool
    five_g_ia5: bool
    five_g_ia4: bool
    n_128_five_g_ia3: bool
    n_128_five_g_ia2: bool
    n_128_five_g_ia1: bool
    five_g_ia0: bool
    eea7: bool
    eea6: bool
    eea5: bool
    eea4: bool
    n_128_eea3: bool
    n_128_eea2: bool
    n_128_eea1: bool
    eea0: bool
    eia7: bool
    eia6: bool
    eia5: bool
    eia4: bool
    n_128_eia3: bool
    n_128_eia2: bool
    n_128_eia1: bool
    eia0: bool
    def __init__(self, five_g_ea7: _Optional[bool] = ..., five_g_ea6: _Optional[bool] = ..., five_g_ea5: _Optional[bool] = ..., five_g_ea4: _Optional[bool] = ..., n_128_five_g_ea3: _Optional[bool] = ..., n_128_five_g_ea2: _Optional[bool] = ..., n_128_five_g_ea1: _Optional[bool] = ..., five_g_ea0: _Optional[bool] = ..., five_g_ia7: _Optional[bool] = ..., five_g_ia6: _Optional[bool] = ..., five_g_ia5: _Optional[bool] = ..., five_g_ia4: _Optional[bool] = ..., n_128_five_g_ia3: _Optional[bool] = ..., n_128_five_g_ia2: _Optional[bool] = ..., n_128_five_g_ia1: _Optional[bool] = ..., five_g_ia0: _Optional[bool] = ..., eea7: _Optional[bool] = ..., eea6: _Optional[bool] = ..., eea5: _Optional[bool] = ..., eea4: _Optional[bool] = ..., n_128_eea3: _Optional[bool] = ..., n_128_eea2: _Optional[bool] = ..., n_128_eea1: _Optional[bool] = ..., eea0: _Optional[bool] = ..., eia7: _Optional[bool] = ..., eia6: _Optional[bool] = ..., eia5: _Optional[bool] = ..., eia4: _Optional[bool] = ..., n_128_eia3: _Optional[bool] = ..., n_128_eia2: _Optional[bool] = ..., n_128_eia1: _Optional[bool] = ..., eia0: _Optional[bool] = ...) -> None: ...

class UeUsageSetting(_message.Message):
    __slots__ = ("ue_s_usage_setting",)
    UE_S_USAGE_SETTING_FIELD_NUMBER: _ClassVar[int]
    ue_s_usage_setting: bool
    def __init__(self, ue_s_usage_setting: _Optional[bool] = ...) -> None: ...

class UeStatus(_message.Message):
    __slots__ = ("s1_mode_reg", "n1_mode_reg")
    S1_MODE_REG_FIELD_NUMBER: _ClassVar[int]
    N1_MODE_REG_FIELD_NUMBER: _ClassVar[int]
    s1_mode_reg: bool
    n1_mode_reg: bool
    def __init__(self, s1_mode_reg: _Optional[bool] = ..., n1_mode_reg: _Optional[bool] = ...) -> None: ...

class UplinkDataStatus(_message.Message):
    __slots__ = ("psi_0", "psi_1", "psi_2", "psi_3", "psi_4", "psi_5", "psi_6", "psi_7", "psi_8", "psi_9", "psi_10", "psi_11", "psi_12", "psi_13", "psi_14", "psi_15")
    PSI_0_FIELD_NUMBER: _ClassVar[int]
    PSI_1_FIELD_NUMBER: _ClassVar[int]
    PSI_2_FIELD_NUMBER: _ClassVar[int]
    PSI_3_FIELD_NUMBER: _ClassVar[int]
    PSI_4_FIELD_NUMBER: _ClassVar[int]
    PSI_5_FIELD_NUMBER: _ClassVar[int]
    PSI_6_FIELD_NUMBER: _ClassVar[int]
    PSI_7_FIELD_NUMBER: _ClassVar[int]
    PSI_8_FIELD_NUMBER: _ClassVar[int]
    PSI_9_FIELD_NUMBER: _ClassVar[int]
    PSI_10_FIELD_NUMBER: _ClassVar[int]
    PSI_11_FIELD_NUMBER: _ClassVar[int]
    PSI_12_FIELD_NUMBER: _ClassVar[int]
    PSI_13_FIELD_NUMBER: _ClassVar[int]
    PSI_14_FIELD_NUMBER: _ClassVar[int]
    PSI_15_FIELD_NUMBER: _ClassVar[int]
    psi_0: bool
    psi_1: bool
    psi_2: bool
    psi_3: bool
    psi_4: bool
    psi_5: bool
    psi_6: bool
    psi_7: bool
    psi_8: bool
    psi_9: bool
    psi_10: bool
    psi_11: bool
    psi_12: bool
    psi_13: bool
    psi_14: bool
    psi_15: bool
    def __init__(self, psi_0: _Optional[bool] = ..., psi_1: _Optional[bool] = ..., psi_2: _Optional[bool] = ..., psi_3: _Optional[bool] = ..., psi_4: _Optional[bool] = ..., psi_5: _Optional[bool] = ..., psi_6: _Optional[bool] = ..., psi_7: _Optional[bool] = ..., psi_8: _Optional[bool] = ..., psi_9: _Optional[bool] = ..., psi_10: _Optional[bool] = ..., psi_11: _Optional[bool] = ..., psi_12: _Optional[bool] = ..., psi_13: _Optional[bool] = ..., psi_14: _Optional[bool] = ..., psi_15: _Optional[bool] = ...) -> None: ...

class UeRadioCapabilityId(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class UeRadioCapabilityIdDeletionIndication(_message.Message):
    __slots__ = ("deletion_request",)
    DELETION_REQUEST_FIELD_NUMBER: _ClassVar[int]
    deletion_request: int
    def __init__(self, deletion_request: _Optional[int] = ...) -> None: ...

class Truncated5gSTmsiConfiguration(_message.Message):
    __slots__ = ("truncated_amf_pointer_value", "truncated_amf_set_id_value")
    TRUNCATED_AMF_POINTER_VALUE_FIELD_NUMBER: _ClassVar[int]
    TRUNCATED_AMF_SET_ID_VALUE_FIELD_NUMBER: _ClassVar[int]
    truncated_amf_pointer_value: int
    truncated_amf_set_id_value: int
    def __init__(self, truncated_amf_pointer_value: _Optional[int] = ..., truncated_amf_set_id_value: _Optional[int] = ...) -> None: ...

class WusAssistanceInformation(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class N5gcIndication(_message.Message):
    __slots__ = ("n5_gcreg",)
    N5_GCREG_FIELD_NUMBER: _ClassVar[int]
    n5_gcreg: bool
    def __init__(self, n5_gcreg: _Optional[bool] = ...) -> None: ...

class NbN1ModeDrxParameters(_message.Message):
    __slots__ = ("nb_n1_mode_drx_value",)
    NB_N1_MODE_DRX_VALUE_FIELD_NUMBER: _ClassVar[int]
    nb_n1_mode_drx_value: int
    def __init__(self, nb_n1_mode_drx_value: _Optional[int] = ...) -> None: ...

class AdditionalConfigurationIndication(_message.Message):
    __slots__ = ("scmr",)
    SCMR_FIELD_NUMBER: _ClassVar[int]
    scmr: bool
    def __init__(self, scmr: _Optional[bool] = ...) -> None: ...

class ExtendedRejectedNssai(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class UeRequestType(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class PagingRestriction(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class Nid(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class PeipsAssistanceInformation(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class FiveGsAdditionalRequestResult(_message.Message):
    __slots__ = ("prd",)
    PRD_FIELD_NUMBER: _ClassVar[int]
    prd: int
    def __init__(self, prd: _Optional[int] = ...) -> None: ...

class NssrgInformation(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class ListOfPlmnsToBeUsedInDisasterCondition(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class RegistrationWaitRange(_message.Message):
    __slots__ = ("minimum_registration_wait_time", "maximum_registration_wait_time")
    MINIMUM_REGISTRATION_WAIT_TIME_FIELD_NUMBER: _ClassVar[int]
    MAXIMUM_REGISTRATION_WAIT_TIME_FIELD_NUMBER: _ClassVar[int]
    minimum_registration_wait_time: int
    maximum_registration_wait_time: int
    def __init__(self, minimum_registration_wait_time: _Optional[int] = ..., maximum_registration_wait_time: _Optional[int] = ...) -> None: ...

class PlmnIdentity(_message.Message):
    __slots__ = ("mcc_digit_1", "mcc_digit_2", "mcc_digit_3", "mnc_digit_3", "mnc_digit_1", "mnc_digit_2")
    MCC_DIGIT_1_FIELD_NUMBER: _ClassVar[int]
    MCC_DIGIT_2_FIELD_NUMBER: _ClassVar[int]
    MCC_DIGIT_3_FIELD_NUMBER: _ClassVar[int]
    MNC_DIGIT_3_FIELD_NUMBER: _ClassVar[int]
    MNC_DIGIT_1_FIELD_NUMBER: _ClassVar[int]
    MNC_DIGIT_2_FIELD_NUMBER: _ClassVar[int]
    mcc_digit_1: int
    mcc_digit_2: int
    mcc_digit_3: int
    mnc_digit_3: int
    mnc_digit_1: int
    mnc_digit_2: int
    def __init__(self, mcc_digit_1: _Optional[int] = ..., mcc_digit_2: _Optional[int] = ..., mcc_digit_3: _Optional[int] = ..., mnc_digit_3: _Optional[int] = ..., mnc_digit_1: _Optional[int] = ..., mnc_digit_2: _Optional[int] = ...) -> None: ...

class ExtendedCagInformationList(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class NsagInformation(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class ProSeRelayTransactionIdentity(_message.Message):
    __slots__ = ("pro_se_relay_transaction_identity_value",)
    PRO_SE_RELAY_TRANSACTION_IDENTITY_VALUE_FIELD_NUMBER: _ClassVar[int]
    pro_se_relay_transaction_identity_value: int
    def __init__(self, pro_se_relay_transaction_identity_value: _Optional[int] = ...) -> None: ...

class RelayKeyRequestParameters(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class RelayKeyResponseParameters(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class PriorityIndicator(_message.Message):
    __slots__ = ("mpsi", "mcsi")
    MPSI_FIELD_NUMBER: _ClassVar[int]
    MCSI_FIELD_NUMBER: _ClassVar[int]
    mpsi: bool
    mcsi: bool
    def __init__(self, mpsi: _Optional[bool] = ..., mcsi: _Optional[bool] = ...) -> None: ...

class SnpnList(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class N3iwfIdentifier(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class TnanInformation(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class RanTimingSynchronization(_message.Message):
    __slots__ = ("rec_req",)
    REC_REQ_FIELD_NUMBER: _ClassVar[int]
    rec_req: bool
    def __init__(self, rec_req: _Optional[bool] = ...) -> None: ...

class ExtendedLadnInformation(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class AlternativeNssai(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class Type6IeContainer(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class Non3gppAccessPathSwitchingIndication(_message.Message):
    __slots__ = ("non_3_gpp_access_path_switching_indication_length", "naps")
    NON_3_GPP_ACCESS_PATH_SWITCHING_INDICATION_LENGTH_FIELD_NUMBER: _ClassVar[int]
    NAPS_FIELD_NUMBER: _ClassVar[int]
    non_3_gpp_access_path_switching_indication_length: int
    naps: bool
    def __init__(self, non_3_gpp_access_path_switching_indication_length: _Optional[int] = ..., naps: _Optional[bool] = ...) -> None: ...

class SnssaiLocationValidityInformation(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class SnssaiTimeValidityInformation(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class Non3gppPathSwitchingInformation(_message.Message):
    __slots__ = ("nsonr",)
    NSONR_FIELD_NUMBER: _ClassVar[int]
    nsonr: bool
    def __init__(self, nsonr: _Optional[bool] = ...) -> None: ...

class PartialNssai(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class Aun3Indication(_message.Message):
    __slots__ = ("aun3_reg",)
    AUN3_REG_FIELD_NUMBER: _ClassVar[int]
    aun3_reg: bool
    def __init__(self, aun3_reg: _Optional[bool] = ...) -> None: ...

class FeatureAuthorizationIndication(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class PayloadContainerInformation(_message.Message):
    __slots__ = ("pru",)
    PRU_FIELD_NUMBER: _ClassVar[int]
    pru: bool
    def __init__(self, pru: _Optional[bool] = ...) -> None: ...

class Aun3DeviceSecurityKey(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class OnDemandNssai(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class ExtendedFiveGmmCause(_message.Message):
    __slots__ = ("sat_nr",)
    SAT_NR_FIELD_NUMBER: _ClassVar[int]
    sat_nr: bool
    def __init__(self, sat_nr: _Optional[bool] = ...) -> None: ...

class AccessTechnologyUtilizationControl(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: bytes
    def __init__(self, value: _Optional[bytes] = ...) -> None: ...

class LpWuspsAssistanceInformation(_message.Message):
    __slots__ = ("raw_value",)
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    raw_value: bytes
    def __init__(self, raw_value: _Optional[bytes] = ...) -> None: ...

class LpWusStatus(_message.Message):
    __slots__ = ("lws",)
    LWS_FIELD_NUMBER: _ClassVar[int]
    lws: bool
    def __init__(self, lws: _Optional[bool] = ...) -> None: ...
