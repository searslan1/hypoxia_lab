"""WBP kalibrasyon düzeltmeleri.

Danışman bildirimi (28 Temmuz 2026):

  - Önceki tek katsayı (2.416, tüm gruplara MVb) GERİ ALINMIŞTIR.
  - Düzeltme uygulanan gruplar:
      CON, DMSO           (akut)   — tüm fazlar, düz katsayı
      CSH_CON, CSH_DMSO   (kronik) — tüm fazlar, düz katsayı
      CSH_IST ilk 8 hayvan         — FAZ-ÖZEL katsayılar (kalibrasyon hatası)
  - CSH_IST'te kalan 4 hayvan normaldir, düzeltme uygulanmaz.
  - CSH_SB, CSH_KET, CSH_IBU dokunulmadan kalır.

Katsayılar MVb (ventilasyon) ve TVb (tidal hacim) için ayrıdır.
f ve VCO2'ye düzeltme uygulanmaz.

⚠️ DİKKAT — CSH_IST'te katsayılar FAZ-ÖZELDİR:

    faz        MVb      TVb     MVb'nin baseline'a oranı
    baseline   2.238    2.167   —
    nHVR       3.230    2.570   x1.44
    hHVR       2.534    2.265   x1.13

Faz-özel katsayı, o grubun faz-içi değişimini (Panel C bulgusu) doğrudan
etkiler. CSH_IST'in normoksik artışı düzeltme sonrası büyür. Katsayının
kalibrasyon hatası mı yoksa BTPS/STPD türü fizyolojik düzeltme mi olduğu
danışmanla teyit edilmelidir (bkz. bildiri/DANISMAN_SORULARI.md, B0).

CSH_CON ve CSH_DMSO'da katsayılar tüm fazlarda aynıdır (2.238 / 2.167);
bu gruplarda faz-içi değişim ve grup-içi yüzdeler DEĞİŞMEZ.
"""

from __future__ import annotations

import pandas as pd

# Faz adları (repo sütun adları) — bkz. bildiri/PROTOKOL.md
BASELINE = "baseline"
NHVR = "normoxia_response"   # pre-CHVR, %21 O2   (kronik)
HHVR = "hypoxia_response"    # CHVR, %10 O2       (kronik)
AHVR = "hvr"                 # akut HVR, %10 O2   (akut)
POST = "post"                # post-akut HVR, %21 O2 (akut)

# Düz katsayı — akut (CON, DMSO) ve kronik (CSH_CON, CSH_DMSO) kontrol grupları.
# Tüm fazlarda aynı; hem akut hem kronik faz adlarını kapsar.
_FLAT_MVB = 2.238
_FLAT_TVB = 2.167
_FLAT = {
    "MVb": {p: _FLAT_MVB for p in (BASELINE, NHVR, HHVR, AHVR, POST)},
    "TVb": {p: _FLAT_TVB for p in (BASELINE, NHVR, HHVR, AHVR, POST)},
}

# CSH_IST ilk 8 hayvan: faz-özel katsayılar
_IST_FIRST8 = {
    "MVb": {BASELINE: 2.238, NHVR: 3.230, HHVR: 2.534},
    "TVb": {BASELINE: 2.167, NHVR: 2.570, HHVR: 2.265},
}

# Grup -> katsayı tablosu
CALIBRATION_TABLE = {
    "CON": _FLAT,             # akut kontrol
    "DMSO": _FLAT,            # akut taşıyıcı
    "CSH_CON": _FLAT,
    "CSH_DMSO": _FLAT,
    "CSH_IST": _IST_FIRST8,   # yalnızca ilk 8 hayvana uygulanır
}

# CSH_IST'te düzeltme uygulanacak hayvan numaraları (ilk 8)
IST_AFFECTED_RATS = tuple(range(1, 9))   # RAT1..RAT8

# Düzeltme uygulanan parametreler
CALIBRATED_PARAMS = ("MVb", "TVb")


def _rat_number(subject: str) -> int | None:
    """'CSH_IST_RAT3' -> 3"""
    import re
    m = re.search(r"RAT(\d+)$", str(subject), re.IGNORECASE)
    return int(m.group(1)) if m else None


def _factor_for(group: str, subject: str, parameter: str, phase: str) -> float:
    """Bir hücre için uygulanacak katsayı; düzeltme yoksa 1.0."""
    table = CALIBRATION_TABLE.get(group)
    if table is None:
        return 1.0
    if parameter not in table:
        return 1.0

    # CSH_IST'te yalnızca ilk 8 hayvan
    if group == "CSH_IST":
        n = _rat_number(subject)
        if n is None or n not in IST_AFFECTED_RATS:
            return 1.0

    return table[parameter].get(phase, 1.0)


def apply_calibration(df_long: pd.DataFrame) -> pd.DataFrame:
    """
    Long-format veri setine grup/hayvan/parametre/faz bazlı kalibrasyon uygular.

    Beklenen sütunlar: Group, Subject, Parameter, Phase, Value.
    """
    df = df_long.copy()
    factors = [
        _factor_for(g, s, p, ph)
        for g, s, p, ph in zip(df["Group"], df["Subject"], df["Parameter"], df["Phase"])
    ]
    df["_calib_factor"] = factors
    df["Value"] = pd.to_numeric(df["Value"], errors="coerce") * df["_calib_factor"]
    return df.drop(columns=["_calib_factor"])


def calibration_report(df_long: pd.DataFrame) -> pd.DataFrame:
    """Hangi hücrelere hangi katsayının uygulandığını raporlar (denetim için)."""
    rows = []
    for g, s, p, ph in zip(
        df_long["Group"], df_long["Subject"], df_long["Parameter"], df_long["Phase"]
    ):
        f = _factor_for(g, s, p, ph)
        if f != 1.0:
            rows.append({
                "Group": g, "Subject": s, "Parameter": p, "Phase": ph, "factor": f
            })
    out = pd.DataFrame(rows)
    if out.empty:
        return out
    return (
        out.groupby(["Group", "Parameter", "Phase"])
        .agg(n_cells=("factor", "size"), factor=("factor", "first"))
        .reset_index()
    )
