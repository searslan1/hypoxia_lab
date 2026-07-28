"""Bildiri Şekil 1 — kronik gruplarda faz boyunca MVb ve TVb değişimi.

Kullanım:  .venv/bin/python bildiri/make_figure.py
Çıktı:     bildiri/SEKIL_1.png
"""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
LONG = ROOT / "outputs" / "dataset_long.csv"
OUT = Path(__file__).resolve().parent / "SEKIL_1.png"

# Repo faz adı -> bildiride kullanılan fizyolojik ad (bkz. PROTOKOL.md)
PHASE_ORDER = ["baseline", "normoxia_response", "hypoxia_response"]
PHASE_LABEL = {
    "baseline": "Baseline\n(%10 O$_2$)",
    "normoxia_response": "Pre-CHVR\n(%21 O$_2$)",
    "hypoxia_response": "CHVR\n(%10 O$_2$)",
}

GROUP_ORDER = ["CSH_CON", "CSH_DMSO", "CSH_IST", "CSH_SB", "CSH_KET", "CSH_IBU"]
GROUP_LABEL = {
    "CSH_CON": "Kontrol",
    "CSH_DMSO": "Taşıyıcı (DMSO)",
    "CSH_IST": "İstradefylline",
    "CSH_SB": "SB-269970",
    "CSH_KET": "Ketanserin",
    "CSH_IBU": "İbuprofen",
}
# Yanıtı korunan gruplar gri tonları, ters dönen gruplar renkli
STYLE = {
    "CSH_CON":  dict(color="#111111", marker="o", lw=2.4, ls="-"),
    "CSH_DMSO": dict(color="#777777", marker="s", lw=1.8, ls="--"),
    "CSH_IST":  dict(color="#4C6EF5", marker="^", lw=1.8, ls="--"),
    "CSH_SB":   dict(color="#E8590C", marker="v", lw=2.2, ls="-"),
    "CSH_KET":  dict(color="#C92A2A", marker="D", lw=2.2, ls="-"),
    "CSH_IBU":  dict(color="#2F9E44", marker="P", lw=2.2, ls="-"),
}

PARAMS = [
    ("MVb", "Dakika ventilasyonu\n(ml·dk$^{-1}$·100 g$^{-1}$)"),
    ("TVb", "Tidal hacim\n(ml/100 g)"),
]


def main() -> None:
    df = pd.read_csv(LONG)
    chronic = df[df["Protocol"] == "Chronic"]

    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.8))
    x = np.arange(len(PHASE_ORDER))

    for ax, (param, ylabel) in zip(axes, PARAMS):
        sub = chronic[chronic["Parameter"] == param]

        for group in GROUP_ORDER:
            g = sub[sub["Group"] == group]
            means, sems = [], []
            for phase in PHASE_ORDER:
                v = g[g["Phase"] == phase]["Value"].dropna()
                means.append(v.mean())
                sems.append(v.std(ddof=1) / np.sqrt(len(v)) if len(v) > 1 else np.nan)

            st = STYLE[group]
            ax.errorbar(
                x, means, yerr=sems,
                label=GROUP_LABEL[group],
                capsize=3, markersize=6, elinewidth=1.1,
                **st,
            )

        ax.set_xticks(x)
        ax.set_xticklabels([PHASE_LABEL[p] for p in PHASE_ORDER], fontsize=9)
        ax.set_ylabel(ylabel, fontsize=10)
        ax.grid(axis="y", alpha=0.25, lw=0.6)
        ax.spines[["top", "right"]].set_visible(False)
        # Pre-CHVR fazını vurgula — ana bulgu burada
        ax.axvspan(0.65, 1.35, color="#FFF3BF", alpha=0.45, zorder=0)

    axes[0].set_title("A. Dakika ventilasyonu", fontsize=11, loc="left", weight="bold")
    axes[1].set_title("B. Tidal hacim", fontsize=11, loc="left", weight="bold")

    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(
        handles, labels,
        loc="lower center", ncol=6, frameon=False,
        fontsize=9, bbox_to_anchor=(0.5, -0.02),
    )

    fig.suptitle(
        "Kronik sürekli hipoksi sonrası faz geçişlerinde ventilatuvar yanıt "
        "(ortalama ± SEM)",
        fontsize=11.5, y=0.99,
    )
    fig.tight_layout(rect=(0, 0.07, 1, 0.96))
    fig.savefig(OUT, dpi=300, bbox_inches="tight")
    print(f"Kaydedildi: {OUT}")


if __name__ == "__main__":
    main()
