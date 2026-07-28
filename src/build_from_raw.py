"""Ham veriden kalibre edilmiş analiz veri seti üretir.

Danışman görüşmesi (28 Temmuz 2026):

  - `data/processed_files/` içindeki dosyalar ESKİ bir katsayı setiyle
    (Baseline 2.238 / nHVR 3.230 / hHVR 2.594) zaten çarpılmıştır.
  - Bu eski set GEÇERSİZDİR. Doğru olan bugünkü settir.
  - Bu nedenle analiz, işlenmiş dosyalardan değil HAM veriden başlar ve
    yalnızca bugünkü katsayılar uygulanır.

Ham veri kaynağı: TEZ ÖNERİ/datahypoxia/raw-data  (RAW_DIR ile değiştirilebilir)

Kullanım:
    .venv/bin/python -m src.build_from_raw
    -> outputs/dataset_long_raw.csv
"""

from __future__ import annotations

import glob
import os
import re
from pathlib import Path

import pandas as pd

# --------------------------------------------------------------------------- #
# Kaynak
# --------------------------------------------------------------------------- #

RAW_DIR = Path(
    os.environ.get(
        "HYPOXIA_RAW_DIR",
        "/Users/macbookpro/Desktop/TEZ ÖNERİ/datahypoxia/raw-data",
    )
)

# Excel'deki faz başlıkları
EXCEL_PHASES = ["NX_Burst", "Baseline", "nHVR", "hHVR"]

# Excel faz adı -> analiz faz adı (bkz. bildiri/PROTOKOL.md)
PHASE_MAP_CHRONIC = {
    "Baseline": "baseline",
    "nHVR": "normoxia_response",   # pre-CHVR, %21 O2
    "hHVR": "hypoxia_response",    # CHVR, %10 O2
}
PHASE_MAP_ACUTE = {
    "Baseline": "baseline",
    "nHVR": "hvr",                 # akut HVR, %10 O2
    "hHVR": "post",                # post-akut HVR, %21 O2
}

ACUTE_GROUPS = ("CON", "DMSO")

# --------------------------------------------------------------------------- #
# Kalibrasyon — 28 Temmuz 2026 danışman bildirimi
# --------------------------------------------------------------------------- #

# Düz katsayı — arıza öncesi ölçülen tüm gruplara, tüm fazlara AYNI.
#
# GEREKÇE: Cihaz arızası (filtre tıkanması) hacim ölçeğini kaydırır, faz
# yanıtının YÖNÜNÜ değiştirmez. Bu nedenle düzeltme tek katsayı olmalıdır.
#
# Faz-özel katsayı kullanılırsa (baseline 2.238 / nHVR 3.230) ilk 8 hayvanın
# gerçek yanıtı (-%19.4) yapay olarak artışa (+%16.3) çevrilir; bu, son 4
# hayvanın fizyolojik yanıtının diğerlerine dayatılması anlamına gelir.
#
# Doğrulama: CSH_IST ham veride
#     ilk 8  baseline -> nHVR :  -19.4 %
#     son 4  baseline -> nHVR :  +16.3 %
# Zıt yönler → fark ölçek değil, biyolojik değişkenlik kaynaklı.
_FLAT = {
    "MVb": {"Baseline": 2.238, "nHVR": 2.238, "hHVR": 2.238},
    "TVb": {"Baseline": 2.167, "nHVR": 2.167, "hHVR": 2.167},
}

CALIBRATION = {
    "CON": _FLAT,
    "DMSO": _FLAT,
    "CSH_CON": _FLAT,
    "CSH_DMSO": _FLAT,
    "CSH_IST": _FLAT,   # yalnızca ilk 8 hayvana (arıza öncesi ölçülenler)
}

IST_AFFECTED = tuple(range(1, 9))   # RAT1..RAT8

# Düzeltme uygulanmayan gruplar: CSH_SB, CSH_KET, CSH_IBU
# Düzeltme uygulanmayan parametreler: f, VCO2
# Düzeltme uygulanmayan faz: NX_Burst (analiz dışı)


def _factor(group: str, rat_no: int, parameter: str, excel_phase: str) -> float:
    table = CALIBRATION.get(group)
    if table is None or parameter not in table:
        return 1.0
    if group == "CSH_IST" and rat_no not in IST_AFFECTED:
        return 1.0
    return table[parameter].get(excel_phase, 1.0)


# --------------------------------------------------------------------------- #
# Okuma
# --------------------------------------------------------------------------- #


def _read_block(filepath: Path, block: str) -> pd.DataFrame | None:
    """Excel'den bir parametre bloğunu (f/TVb/MVb/VCO2) okur."""
    d = pd.read_excel(filepath, sheet_name=0, header=None)
    hits = [i for i in range(len(d)) if str(d.iloc[i, 0]).strip() == block]
    if not hits:
        return None
    start = hits[0] + 2
    b = d.iloc[start : start + 12, [0, 1, 2, 3, 4]].copy()
    b.columns = ["Subject"] + EXCEL_PHASES
    for c in EXCEL_PHASES:
        b[c] = pd.to_numeric(b[c], errors="coerce")
    return b.dropna(subset=["Subject"]).reset_index(drop=True)


def build_long_from_raw(raw_dir: Path = RAW_DIR) -> pd.DataFrame:
    """Ham Excel dosyalarından kalibre edilmiş uzun-format veri seti üretir."""
    records = []

    for n in range(1, 9):
        for suffix, blocks in [("1_*_fR_Vt", ["f", "TVb"]), ("2_*_V_VCO2", ["MVb", "VCO2"])]:
            matches = glob.glob(str(raw_dir / f"{n}_{suffix}.xlsx"))
            if not matches:
                continue
            path = Path(matches[0])
            group = re.search(
                r"\d+_\d_(.+?)_(?:fR_Vt|V_VCO2)", path.name
            ).group(1)
            protocol = "Acute" if group in ACUTE_GROUPS else "Chronic"
            phase_map = PHASE_MAP_ACUTE if protocol == "Acute" else PHASE_MAP_CHRONIC

            for block in blocks:
                data = _read_block(path, block)
                if data is None:
                    continue

                for idx, row in data.iterrows():
                    rat_no = idx + 1
                    for excel_phase, analysis_phase in phase_map.items():
                        raw_value = row[excel_phase]
                        if pd.isna(raw_value):
                            continue
                        k = _factor(group, rat_no, block, excel_phase)
                        records.append({
                            "Subject": str(row["Subject"]).strip(),
                            "Group": group,
                            "Protocol": protocol,
                            "Parameter": block,
                            "Phase": analysis_phase,
                            "Value": raw_value * k,
                            "raw_value": raw_value,
                            "calibration_factor": k,
                        })

    return pd.DataFrame(records)


def main() -> None:
    out_dir = Path("outputs")
    out_dir.mkdir(exist_ok=True)

    df = build_long_from_raw()
    df.to_csv(out_dir / "dataset_long_raw.csv", index=False)

    print(f"Ham veriden üretildi: {len(df)} satır")
    print(f"  gruplar : {df['Group'].nunique()}")
    print(f"  denekler: {df['Subject'].nunique()}")
    print()
    applied = df[df.calibration_factor != 1.0]
    print("Uygulanan kalibrasyon:")
    summary = (
        applied.groupby(["Group", "Parameter", "Phase"])
        .agg(n=("calibration_factor", "size"), k=("calibration_factor", "first"))
        .reset_index()
    )
    print(summary.to_string(index=False))
    print(f"\nÇıktı: {out_dir / 'dataset_long_raw.csv'}")


if __name__ == "__main__":
    main()
