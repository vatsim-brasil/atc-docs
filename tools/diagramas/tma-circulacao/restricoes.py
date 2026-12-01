"""Restrições de altitude das cartas STAR e SID (TMA São Paulo: AIRAC 2508A1 a 2610A1;
TMA Belo Horizonte: AIRAC 2612A2).

Chave: nome do procedimento como no pacote (sem a transição). Valor: fixo ->
restrição. Formato: "<FL100" no nível ou abaixo, ">FL100" no nível ou acima,
"=FL100" no nível, "8000-FL090" janela (de baixo para cima). Altitudes em pés.
Atualize junto com as cartas: o gerador só usa estes valores para estimar os
níveis nos cruzamentos.
"""

STAR = {
    # SBGR
    "MOLLE1D": {"GR071": "<FL270", "GR072": "<FL230", "GR073": "<FL270", "GR327": ">FL240", "GR074": "<FL230",
                "GR249": ">FL190", "GR076": ">FL160", "GR077": "=FL140", "GR252": "=FL140",
                "SANPA": "8000-FL090", "GR283": "<8000", "LOMEN": ">6000"},
    "MOLLE1C": {"GR071": "<FL270", "GR072": "<FL230", "GR073": "<FL270", "GR327": ">FL240", "GR074": "<FL230",
                "GR249": ">FL190", "GR076": ">FL160", "GR077": "=FL140", "GR252": "=FL140",
                "SANPA": "FL090-FL100", "UTKUG": ">6000"},
    "SANPA1A": {"VUNOX": "<FL220", "GR259": "<FL180", "GR262": "<FL160", "SANPA": "8000-FL090",
                "GR283": "<8000", "LOMEN": ">6000"},
    "VUNOX1B": {"VUNOX": "<FL220", "GR259": "<FL180", "GR262": "<FL160", "SANPA": "FL090-FL100", "UTKUG": ">6000"},
    "EDMUS1B": {"EDMUS": "<FL170", "NIBVO": "<FL150", "GR278": "8000-FL090", "GR282": "<8000", "UTKUG": ">6000",
                # mesmo nome no pacote para a chegada de SBKP pista 15
                "KP153": ">FL230", "KP213": ">FL140", "KP212": ">FL130", "KP211": ">FL120", "KP209": "<FL110",
                "KP207": ">FL090", "ITEDI": ">6000"},
    "EDMUS2A": {"EDMUS": "<FL260", "POLYP": "<FL150", "GR284": ">FL110", "GR286": "=FL110", "GR283": "=FL100",
                "GR287": "<FL090", "GR288": "7000-8000", "GR289": "=7000", "LOMEN": ">6000"},
    # SBSP
    "ORESU1A": {"ENTIT": "<FL270", "NEKIG": "<FL230", "SP031": ">FL200", "RUSTE": "FL200-FL240",
                "ORESU": "FL130-FL170", "PRUMO": ">FL120", "IROPU": "8000-FL090", "LUVDI": ">5500"},
    "ORESU1B": {"ENTIT": "<FL270", "NEKIG": "<FL230", "SP031": ">FL200", "RUSTE": "FL200-FL240",
                "ORESU": "FL130-FL170", "PRUMO": ">FL120", "KOMGU": "=FL090", "SP098": "=FL090", "OGTAL": ">6000"},
    "OGTAL2A": {"ANISE": "<FL230", "SP091": "<FL200", "MANLO": "<FL260", "OGTAL": "<FL120", "SP099": "=FL090",
                "SP101": "=FL090", "SP032": ">7000", "KOMGU": ">5500"},
    "ANISE1A": {"ANISE": "<FL170", "SP091": "<FL140", "OGTAL": ">6000"},
    "IBDAL2A": {"MANLO": "<FL190", "ESUNI": ">6000"},
    # SBKP
    "ITEDI1A": {"ENTIT": "<FL190", "KP203": "<FL110", "KP204": "<FL090", "ITEDI": ">6000",
                "KP153": ">FL230", "KP213": ">FL140", "KP212": ">FL130", "KP211": ">FL120", "KP209": "<FL110",
                "KP207": ">FL090"},
    "VERME1A": {"GNOME": "FL160-FL170", "KP219": ">FL160", "KP217": "<FL120", "KP216": ">FL100", "KP214": "<8000",
                "NILKA": ">6500"},
    "UTLOT3A": {"UTLOT": "<FL160", "NOBRE": ">6000"},
    "ENTIT1A": {"ENTIT": "<FL220", "KP204": ">FL150", "KP226": "<FL140", "KP227": ">FL090", "KP228": ">8000",
                "KP209": ">6500"},
    "EDMUS1A": {"EDMUS": "<FL300", "KP153": ">FL230", "KP154": "<FL180", "KP213": ">FL120", "KP231": ">FL100",
                "KP269": "7000-8000", "KP191": ">6500"},
    "UBKUP2A": {"KP201": "<FL170", "NILKA": ">FL120", "KP221": ">FL090", "KP222": "<7500", "UBKUP": ">6500",
                "KP224": ">FL120", "KP223": "<FL090", "KP271": "=8000"},
    # SBCF (TMA Belo Horizonte, AIRAC 2612A2)
    "APORT1A": {"APORT": "<FL260", "CF119": ">FL160", "CF153": ">10000"},
    "BOGUP1A": {"CF159": "<FL140", "CF161": ">FL120", "OSOMI": ">7000"},
    "BOGUP1B": {"CF137": ">FL160", "CF136": ">FL140", "CF169": ">10000", "CF134": ">9000", "CF199": ">8000"},
    "KIMUS2B": {"APORT": "<FL260", "CF151": "<FL220", "CF149": ">FL190", "CF148": ">FL150", "CF147": ">FL150",
        "CF146": "<FL140", "CF144": ">FL110", "CF037": ">FL120", "CF047": "8000-9000", "VADON": ">7000"},
    "KUBLU1A": {"KUBLU": "<FL210", "CF167": "<FL120", "CF158": ">10000", "AKPUV": "7000-8000"},
    "KUBLU1B": {"CF141": "FL170-FL190", "CF138": ">FL150", "CF169": ">10000", "CF134": ">9000", "CF199": ">8000"},
    "KUGUT2A": {"KIMUS": ">FL150", "CF162": ">FL150", "CF156": ">FL110", "CF172": ">10000"},
    # SBBH
    "ILMEP1A": {"ILMEP": "FL150-FL160", "BH137": "9000-10000", "BH136": ">7000", "TEDIP": ">6500"},
    "ILMEP1B": {"ILMEP": "FL150-FL160", "BH152": "<10000", "BH144": "=8000", "GERBO": ">8000"},
    "NELOD1A": {"BH142": "=10000", "BH163": "<10000", "NELOD": "=10000", "BH138": "=9000", "MUGIV": "=9000",
        "TEDIP": ">6500"},
    "NELOD1B": {"NIPDA": "FL150-FL170", "BH128": "<10000", "BH166": "<9000", "BH076": ">FL150", "BH163": "<10000",
        "NEBUD": "<9000", "NELOD": "=8000", "TIDPA": ">8000"},
    "UMGIV1A": {"UMGIV": ">FL150", "BH156": "<FL110", "BH154": ">10000", "BH153": "7000-8000", "EGUXA": "=6500"},
    "UMGIV1B": {"UMGIV": ">FL150", "BH156": "<FL110", "BH141": ">10000", "BH147": "=8000", "BH118": "=8000",
        "BH139": "=8000", "BH144": "=8000", "GERBO": ">8000"},
}

SID = {
    # SBGR
    "AMVUL6A": {"GR222": "<FL100", "GR217": ">FL100", "GR223": ">FL180", "GR224": ">FL250"},
    "REORI3A": {"GR222": "<FL100", "GR217": ">FL100", "GR223": ">FL180", "GR224": ">FL250"},
    "EKOPO1A": {"GR027": "<FL100", "EKOPO": "<FL130"},
    "NIBRU3A": {"GR209": "<6000", "EKOPO": "<FL130"},
    "UREMI3A": {"GR209": "<6000", "EKOPO": "<FL130"},
    "ORONU1A": {"GR316": "<FL100", "GR223": ">FL180", "GR224": ">FL250"},
    "ORONU1B": {"GR324": ">FL100", "GR292": ">FL110", "GR021": "<FL120", "GR022": ">FL130", "GERKA": "<FL140"},
    "ZORZA3A": {"GR027": "7000-FL090", "GR212": "<FL160", "CGO": ">FL100", "GR214": ">FL240", "GR216": ">FL270"},
    "CGO5A": {"GR319": "6000-7000", "GR212": "<FL160", "CGO": ">FL100", "GR214": ">FL240", "GR216": ">FL270"},
    "ISNAP2A": {"GR237": ">6500", "GR242": "<FL160", "ISOXO": ">FL160", "ORIMU": "<FL220"},
    "EVNEB3A": {"GR237": ">6500", "GR242": "<FL160", "ISOXO": ">FL160", "ORIMU": "<FL220"},
    "XOLUS1A": {"GR081": "FL100-FL110", "GR082": ">FL120", "GR083": ">FL130", "GR084": "<FL150",
                "GR086": "FL160-FL170", "XOLUS": "<FL190"},
    "ZORZA5B": {"GR237": ">6500", "CGO": ">FL100", "GR219": ">FL190", "UGTIX": ">FL250"},
    "CGO4B": {"GR237": ">6500", "CGO": ">FL100", "GR219": ">FL190", "UGTIX": ">FL250"},
    "AKRER3A": {"GR048": ">6000", "AKRER": "<8000", "XOGOD": "<FL100", "UMRAR": "<FL110", "UBRAM": "FL120-FL130"},
    # SBSP
    "BAIAN3A": {"SP103": ">FL140", "ISOXO": ">FL170", "ORIMU": "<FL220"},
    "BAIAN3B": {"VUNVU": ">5500", "SP103": ">FL140", "ISOXO": ">FL170", "ORIMU": "<FL220"},
    "SEDLO1A": {"SP083": "<7500"},
    "UTKOM1A": {"SP106": "<7500"},
    "UBRAM1A": {"SP081": "=6000", "SP039": ">8000", "SP038": "=FL090", "XOGOD": "<FL100", "UMRAR": "<FL110",
                "UBRAM": ">FL120", "ASETA": ">FL150"},
    "UBRAM1B": {"SP079": "6000-8000", "SP038": "=FL090", "XOGOD": "<FL100", "UMRAR": "<FL110", "UBRAM": ">FL120",
                "ASETA": ">FL150"},
    "UGTIX1B": {"SP083": "<7500", "SP084": ">FL100", "SP086": ">FL130", "UGTIX": ">FL240", "SP087": ">FL250"},
    "UGTIX2A": {"SP106": "<7500", "SP084": ">FL100", "SP086": ">FL130", "UGTIX": ">FL240", "SP087": ">FL250"},
    # SBKP
    "EGEVA1B": {"KP144": "<FL080", "KP257": "<FL100", "KP274": "<FL230"},
    "SOVSI1A": {"KP259": "7000-8000", "KP261": ">FL100", "KP136": "FL110-FL170"},
    "EGBEN1A": {"EGBEN": "<8000", "KP242": "FL090-FL130", "KP243": ">FL130", "URRAO": ">FL140", "KP244": ">FL190",
                "DEXIB": ">FL100", "GERTU": ">FL200", "KP179": ">FL160"},
    "ISMOB1A": {"EGBEN": "<8000", "DEXIB": ">FL100", "KP179": ">FL160"},
    "EGEVA1A": {"KP263": "<FL090"},
    "KONVI2B": {"KP254": ">4500", "KP267": ">5000", "KP256": "<7000", "KP243": ">FL130", "URRAO": ">FL140",
                "KP244": ">FL190"},
    "KONVI2C": {"EGBEN": "6000-8000", "KP249": "FL090-FL100", "KONVI": "<FL130"},
    "KONVI2D": {"KP254": ">4500", "KP267": ">5000", "KP256": "<7000", "KP249": "FL090-FL100", "KONVI": "<FL130"},
    "OBLUG2A": {"KP266": "<FL110", "KP268": "<FL200"},
    "OPGUN2A": {"GERTU": ">FL190", "KP179": ">FL160"},
    "OSUDO4A": {"KP238": ">FL090", "KP264": "<FL200", "KP239": ">FL140", "OPNOB": "<FL230", "KP246": ">8000",
                "KP247": ">FL110", "KP248": "<FL170"},
    "UGIKI1A": {"KP251": ">6000", "KP127": "8000-FL100", "MUDET": ">FL120", "GUABO": ">FL170"},
    "UGIKI1B": {"KP259": "7000-8000", "KP262": ">FL100", "KP127": "<FL110", "MUDET": ">FL120"},
    # SBCF (TMA Belo Horizonte, AIRAC 2612A2)
    "BIXEM1A": {"CF001": ">6000", "BIXEM": "8000-9000", "MUKAN": ">9000", "CF078": ">FL150", "TRIVI": ">FL120",
        "CF076": ">FL140", "CF003": ">FL150", "CF187": ">FL170", "EGLEP": ">FL120", "CF073": ">FL150",
        "LOGUP": ">FL170"},
    "BUSUP1C": {"BUSUP": "<9000"},
    "EKUBA1C": {"CF127": ">5500", "CF124": "<6000", "EKUBA": ">8000", "CF129": "<9000", "CF131": "<9000"},
    "ENLUN1A": {"ENLUN": "<10000", "CF088": ">FL130", "CF186": ">FL180", "CF092": ">FL180", "CF089": ">FL160",
        "CF143": "<FL110"},
    "KUGUT1C": {"KUGUT": ">6500", "CF132": "=8000", "NEBUS": "=8000", "ESLUM": "<FL280"},
    "NEBUS1A": {"VADON": ">8000", "CF079": ">9000", "NEBUS": ">FL110", "LITUK": "<FL140", "CF081": ">FL140",
        "GAZAR": ">FL150", "ESLUM": "<FL280"},
    "ARSEB1D": {"ARSEB": "6500-8000"},
    "ISLEX1B": {"ISLEX": "<8000", "CF123": "<FL140", "CF184": ">FL160", "CF183": ">FL160", "CF182": ">FL160",
        "CF109": "<FL120"},
    "ISRUG1B": {"ISRUG": "<FL130"},
    "MUKAN1B": {"CF104": ">7000", "MUKAN": ">8000", "EGLEP": ">FL120", "CF073": ">FL150", "LOGUP": ">FL170",
        "CF107": ">FL120", "CF106": ">FL120", "CF003": ">FL150"},
    "OPTIV1B": {"CF164": ">FL110", "MUGIV": ">FL120", "GELOR": ">FL150", "UGVUS": "<FL170", "ESLUM": "<FL280",
        "CF112": ">FL110", "NEBUS": ">FL150", "LITUK": ">FL170"},
    # SBBH
    "ARMOM1A": {"BH088": "4800-7000", "NEBUS": "<7000", "BH089": "7500-8000", "ASBEG": "<9000", "BH097": "<10000",
        "BH108": "FL130-FL140", "BH099": ">FL150", "BH101": ">FL200"},
    "ASBEG1A": {"BH088": "4800-7000", "NEBUS": "<7000", "BH089": "7500-8000", "ASBEG": "<9000", "BH093": ">FL110",
        "BH098": ">FL120", "BH096": ">FL130", "BUTAM": "<FL150"},
    "NICAR1A": {"BH088": "4800-7000", "NEBUS": "<7000", "BH089": "7500-8000", "BH091": "<9000"},
    "OPTUK1A": {"BH088": "4800-7000", "OPTUK": ">8000", "BH107": "FL110-FL120", "BH092": "<FL130", "BH169": "<FL140",
        "BH171": "<FL160", "BH172": "<FL150", "BH168": "<FL140", "LOGUP": "<FL160", "BH106": ">9000",
        "UGVUS": "FL140-FL150", "GAZAR": ">FL150", "ESLUM": "<FL280"},
    "UTMEB1C": {"BH088": "4800-7000", "NEBUS": "<7000", "BH149": "=8000", "UTMEB": "=8000", "BH167": "=8000"},
    "EROGA1B": {"BH109": ">4000", "BH111": ">5500", "BH121": ">7000", "IVROD": ">9000", "GELOR": "10000-FL110",
        "BH126": "FL120-FL130", "BH127": "FL130-FL140", "EROGA": ">FL150", "BH128": ">FL170"},
    "SIBON1B": {"BH109": ">4000", "BH111": ">5500", "SIBON": ">9000", "BH118": ">FL110", "BH119": ">FL130"},
    "IVROD1B": {"BH109": ">4000", "BH111": ">5500", "BH121": ">7000", "IVROD": ">9000", "BH124": ">FL110",
        "OGMOM": "<FL170", "GAZAR": ">FL150", "ESLUM": "<FL280"},
    "TRIVI1B": {"BH109": ">4000", "BH111": ">5500", "TRIVI": "<7000", "BH113": "<7000", "BH114": "<9000",
        "BH116": "<FL110"},
}


def pes(txt):
    return int(txt[2:]) * 100 if txt.startswith("FL") else int(txt)


def faixa(r):
    """Restrição -> (mínimo, máximo) em pés; None quando não limita."""
    if r[0] == "<":
        return (None, pes(r[1:]))
    if r[0] == ">":
        return (pes(r[1:]), None)
    if r[0] == "=":
        v = pes(r[1:])
        return (v, v)
    lo, hi = r.split("-")
    return (pes(lo), pes(hi))
