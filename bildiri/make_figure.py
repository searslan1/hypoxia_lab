"""Bildiri Şekil 1 — VAH kanıtı + ilaç etkisi.

Panel A: Akut kontrol <-> kronik kontrol, eşleşen gaz koşullarında (VAH)
Panel B: Kronik gruplarda normoksik yanıt (%21 O2) — ilaç etkisi

Kaynak: outputs/dataset_long_raw.csv (src/build_from_raw.py çıktısı).
Danışman kalibrasyonu uygulanmış hâldedir; ayrıntı src/build_from_raw.py.

Kullanım:
    .venv/bin/python -m src.build_from_raw
    .venv/bin/python bildiri/make_figure.py
Çıktı: bildiri/SEKIL_1.png
"""

from pathlib import Path
import warnings

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")

ROOT = Path(__file__).resolve().parent.parent
LONG = ROOT / "outputs" / "dataset_long_raw.csv"
OUT = Path(__file__).resolve().parent / "SEKIL_1.png"

GROUPS = [
    ("CSH_CON", "Kontrol", "#111111"),
    ("CSH_DMSO", "DMSO", "#868E96"),
    ("CSH_IST", "İstradefylline", "#4C6EF5"),
    ("CSH_SB", "SB-269970", "#E8590C"),
    ("CSH_KET", "Ketanserin", "#C92A2A"),
    ("CSH_IBU", "İbuprofen", "#2F9E44"),
]

# Holm düzeltmeli, outputs/ analizinden
STARS_B = {"CSH_IST": "**", "CSH_SB": "***", "CSH_KET": "***", "CSH_IBU": "***"}


def cell(df, group, phase, param="MVb"):
    v = df[(df.Group == group) & (df.Parameter == param) & (df.Phase == phase)].Value.dropna()
    return v.mean(), (v.std(ddof=1) / np.sqrt(len(v)) if len(v) > 1 else np.nan), len(v)


def main() -> None:
    if not LONG.exists():
        raise SystemExit(f"{LONG} yok. Önce: .venv/bin/python -m src.build_from_raw")
    df = pd.read_csv(LONG)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 5.0))

    # ---------------- Panel A: VAH ----------------
    conds = [
        ("Normoksik\n(%21 O$_2$)", ("CON", "post"), ("CSH_CON", "normoxia_response")),
        ("Hipoksik\n(%10 O$_2$)", ("CON", "hvr"), ("CSH_CON", "hypoxia_response")),
    ]
    x = np.arange(2)
    w = 0.34
    am, ae, cm, ce = [], [], [], []
    for _, a, c in conds:
        m, e, _ = cell(df, *a); am.append(m); ae.append(e)
        m, e, _ = cell(df, *c); cm.append(m); ce.append(e)

    ax1.bar(x - w/2, am, w, yerr=ae, capsize=4, color="#DEE2E6",
            edgecolor="#333", lw=1.1, label="Akut kontrol (n=12)")
    ax1.bar(x + w/2, cm, w, yerr=ce, capsize=4, color="#495057",
            edgecolor="#111", lw=1.1, label="Kronik kontrol (n=12)")

    for i in range(2):
        top = max(am[i] + ae[i], cm[i] + ce[i])
        ax1.plot([x[i]-w/2, x[i]-w/2, x[i]+w/2, x[i]+w/2],
                 [top*1.05, top*1.09, top*1.09, top*1.05], lw=1.1, c="#111")
        ax1.text(x[i], top*1.10, "**", ha="center", fontsize=12)

    ax1.set_xticks(x)
    ax1.set_xticklabels([c[0] for c in conds], fontsize=9.5)
    ax1.set_ylabel("Dakika ventilasyonu\n(ml·dk$^{-1}$·100 g$^{-1}$)", fontsize=10)
    ax1.set_title("A. Ventilatuvar aklimatizasyon", fontsize=11, loc="left", weight="bold")
    ax1.legend(frameon=False, fontsize=8.5, loc="upper left")
    ax1.spines[["top", "right"]].set_visible(False)
    ax1.grid(axis="y", alpha=0.22, lw=0.6)
    ax1.set_ylim(0, 3050)

    # ---------------- Panel B: ilaç etkisi ----------------
    means, sems, labels, colors = [], [], [], []
    for grp, lab, col in GROUPS:
        m, e, n = cell(df, grp, "normoxia_response")
        means.append(m); sems.append(e)
        labels.append(f"{lab}\n(n={n})"); colors.append(col)

    xb = np.arange(len(GROUPS))
    ax2.bar(xb, means, 0.62, yerr=sems, capsize=4, color=colors,
            edgecolor="#111", lw=1.0, alpha=0.9)
    ax2.axhline(means[0], color="#111", ls=":", lw=1.2, zorder=0)

    for i, (grp, _, _) in enumerate(GROUPS):
        if grp in STARS_B:
            ax2.text(xb[i], means[i] + sems[i] + 60, STARS_B[grp],
                     ha="center", fontsize=11)

    ax2.set_xticks(xb)
    ax2.set_xticklabels(labels, fontsize=8.2, rotation=20, ha="right")
    ax2.set_ylabel("Dakika ventilasyonu\n(ml·dk$^{-1}$·100 g$^{-1}$)", fontsize=10)
    ax2.set_title("B. Normoksik yanıt (%21 O$_2$) — kronik gruplar",
                  fontsize=11, loc="left", weight="bold")
    ax2.spines[["top", "right"]].set_visible(False)
    ax2.grid(axis="y", alpha=0.22, lw=0.6)
    ax2.set_ylim(0, 2150)

    fig.tight_layout()
    fig.savefig(OUT, dpi=300, bbox_inches="tight")
    print(f"Kaydedildi: {OUT}")


if __name__ == "__main__":
    main()
