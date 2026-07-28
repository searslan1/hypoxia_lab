"""Bildiri Şekil 1 — VAH kanıtı + yanıtın yönü.

Panel A: Akut kontrol <-> kronik kontrol, eşleşen gaz koşullarında (VAH kanıtı)
Panel B: Her grubun kendi baseline'ına göre % değişimi (körelme mi, ters dönme mi)

NOT (28 Temmuz 2026): Gruplar arası mutlak düzey paneli (eski Panel B)
ÇIKARILMIŞTIR. Danışman bildirimine göre CSH_SB, CSH_KET ve CSH_IBU gruplarına
kalibrasyon katsayısı uygulanmamaktadır; CSH_CON ise x2.238 ile düzeltilmektedir.
Bu nedenle gruplar arası mutlak karşılaştırma farklı ölçekleri kıyaslamakta ve
etki büyüklüklerini yapay olarak şişirmektedir (g = -5.8 ... -6.1).

Kalan iki panel ölçek açısından güvenlidir:
  - Panel A: akut ve kronik kontrolün ikisi de x2.238 ile düzeltilmiştir.
  - Panel B: grup-içi oran karşılaştırması; düz katsayı oranı değiştirmez.

⚠️ CSH_IST Panel B'de faz-özel katsayı nedeniyle şüphelidir (bkz. calibration.py).

Kullanım:  .venv/bin/python bildiri/make_figure_vah.py
Çıktı:     bildiri/SEKIL_1_VAH.png
"""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.calibration import apply_calibration

ROOT = Path(__file__).resolve().parent.parent
LONG = ROOT / "outputs" / "dataset_long.csv"
OUT = Path(__file__).resolve().parent / "SEKIL_1_VAH.png"

GROUP_LABEL = {
    "CSH_CON": "Kontrol",
    "CSH_DMSO": "DMSO",
    "CSH_IST": "İstradefylline",
    "CSH_SB": "SB-269970",
    "CSH_KET": "Ketanserin",
    "CSH_IBU": "İbuprofen",
}
ORDER = ["CSH_CON", "CSH_DMSO", "CSH_IST", "CSH_SB", "CSH_KET", "CSH_IBU"]
COLORS = {
    "CSH_CON": "#111111",
    "CSH_DMSO": "#888888",
    "CSH_IST": "#4C6EF5",
    "CSH_SB": "#E8590C",
    "CSH_KET": "#C92A2A",
    "CSH_IBU": "#2F9E44",
}


def mean_sem(df, protocol, group, phase, param="MVb"):
    v = pd.to_numeric(
        df[
            (df.Protocol == protocol)
            & (df.Group == group)
            & (df.Parameter == param)
            & (df.Phase == phase)
        ]["Value"],
        errors="coerce",
    ).dropna()
    return v.mean(), (v.std(ddof=1) / np.sqrt(len(v)) if len(v) > 1 else np.nan), len(v)


def main() -> None:
    df = pd.read_csv(LONG)
    # Danışman bildirimi (28 Tem 2026): grup/faz bazlı MVb-TVb kalibrasyonu
    df = apply_calibration(df)
    fig, (ax1, ax3) = plt.subplots(1, 2, figsize=(12, 4.9))

    # ---------------- Panel A: VAH kanıtı ----------------
    # Akut kontrol vs kronik kontrol, eşleşen gaz koşulları
    conds = [
        ("Normoksik\n(%21 O$_2$)", ("Acute", "CON", "post"), ("Chronic", "CSH_CON", "normoxia_response")),
        ("Hipoksik\n(%10 O$_2$)", ("Acute", "CON", "hvr"), ("Chronic", "CSH_CON", "hypoxia_response")),
    ]
    x = np.arange(len(conds))
    w = 0.34

    acute_m, acute_e, chr_m, chr_e = [], [], [], []
    for _, a, c in conds:
        m, e, _ = mean_sem(df, *a)
        acute_m.append(m); acute_e.append(e)
        m, e, _ = mean_sem(df, *c)
        chr_m.append(m); chr_e.append(e)

    ax1.bar(x - w/2, acute_m, w, yerr=acute_e, capsize=4,
            color="#DEE2E6", edgecolor="#333", lw=1.1, label="Akut kontrol (n=12)")
    ax1.bar(x + w/2, chr_m, w, yerr=chr_e, capsize=4,
            color="#495057", edgecolor="#111", lw=1.1, label="Kronik kontrol (n=12)")

    # Anlamlılık işaretleri (Holm düzeltmeli, vah_acute_vs_chronic.csv'den)
    for i, star in enumerate(["**", "**"]):
        top = max(acute_m[i] + acute_e[i], chr_m[i] + chr_e[i])
        ax1.plot([x[i]-w/2, x[i]-w/2, x[i]+w/2, x[i]+w/2],
                 [top*1.05, top*1.09, top*1.09, top*1.05], lw=1.1, c="#111")
        ax1.text(x[i], top*1.10, star, ha="center", fontsize=12)

    ax1.set_xticks(x)
    ax1.set_xticklabels([c[0] for c in conds], fontsize=9.5)
    ax1.set_ylabel("Dakika ventilasyonu\n(ml·dk$^{-1}$·100 g$^{-1}$)", fontsize=10)
    ax1.set_title("A. Ventilatuvar aklimatizasyon kanıtı", fontsize=11, loc="left", weight="bold")
    ax1.legend(frameon=False, fontsize=8.5, loc="upper left", bbox_to_anchor=(0.0, 1.0))
    ax1.spines[["top", "right"]].set_visible(False)
    ax1.grid(axis="y", alpha=0.22, lw=0.6)
    ax1.set_ylim(0, 7400)

    # ---------------- Panel B (eski C): yanıtın yönü ----------------
    # Her grubun KENDİ baseline'ına göre % değişimi (%10 -> %21 geçişi)
    labels = [GROUP_LABEL[g] for g in ORDER]
    pct, pct_err = [], []
    for g in ORDER:
        bl_m, _, n_bl = mean_sem(df, "Chronic", g, "baseline")
        nx_m, nx_e, _ = mean_sem(df, "Chronic", g, "normoxia_response")
        pct.append((nx_m - bl_m) / bl_m * 100)
        pct_err.append(nx_e / bl_m * 100)

    xc = np.arange(len(ORDER))
    bar_colors = [COLORS[g] for g in ORDER]
    ax3.bar(xc, pct, 0.62, yerr=pct_err, capsize=4,
            color=bar_colors, edgecolor="#111", lw=1.0, alpha=0.9)

    # Sıfır çizgisi — yönün ayrım noktası
    ax3.axhline(0, color="#111", lw=1.6, zorder=3)

    # Yön etiketleri
    ax3.text(0.02, 0.94, "↑ ventilasyon artıyor", transform=ax3.transAxes,
             fontsize=8.5, color="#2B8A3E", weight="bold", va="top")
    ax3.text(0.02, 0.06, "↓ ventilasyon azalıyor", transform=ax3.transAxes,
             fontsize=8.5, color="#C92A2A", weight="bold", va="bottom")

    # Holm düzeltmeli p — outputs/vah_within_group_change.csv (MVb, normoxia_response)
    pct_stars = {
        "CSH_CON": "***",    # p=0.00031
        "CSH_DMSO": "***",   # p<0.001
        "CSH_IST": "***",    # p<0.001  (kalibrasyon sonrası)
        "CSH_SB": "***",     # p<0.001
        "CSH_KET": "***",    # p<0.001
        "CSH_IBU": "***",    # p<0.001
    }
    for i, (g, v) in enumerate(zip(ORDER, pct)):
        offset = 2.2 if v >= 0 else -2.2
        va = "bottom" if v >= 0 else "top"
        ax3.text(xc[i], v + np.sign(v) * pct_err[i] + offset, pct_stars[g],
                 ha="center", va=va, fontsize=10)

    ax3.set_xticks(xc)
    ax3.set_xticklabels(labels, fontsize=8.6, rotation=20, ha="right")
    ax3.set_ylabel("Baseline'a göre değişim (%)\n(%10 O$_2$ → %21 O$_2$)", fontsize=10)
    ax3.set_title("B. Yanıtın yönü — grup içi değişim",
                  fontsize=11, loc="left", weight="bold")
    ax3.spines[["top", "right"]].set_visible(False)
    ax3.grid(axis="y", alpha=0.22, lw=0.6)
    ax3.set_ylim(-45, 95)

    # CSH_IST faz-özel kalibrasyon uyarısı — bkz. src/calibration.py
    ist_i = ORDER.index("CSH_IST")
    ax3.annotate(
        "faz-özel kalibrasyon\n(ilk 8 hayvan)",
        xy=(xc[ist_i] + 0.30, pct[ist_i] + pct_err[ist_i] + 3),
        xytext=(xc[ist_i] + 1.65, 84),
        fontsize=7.4, color="#862E9C", ha="center", va="center",
        arrowprops=dict(arrowstyle="->", color="#862E9C", lw=0.9),
    )

    fig.tight_layout()
    fig.savefig(OUT, dpi=300, bbox_inches="tight")
    print(f"Kaydedildi: {OUT}")


if __name__ == "__main__":
    main()
