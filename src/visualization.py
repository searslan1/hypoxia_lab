"""
Öznitelik mühendisliği sonuçlarının mekanizmik yorum için görselleştirilmesi.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler


FEATURE_LABELS = {
    "Feature_MVb_Response": "MVb Yanıt Büyüklüğü (mL/min)",
    "Feature_Central_Plasticity": "Santral Plastisite Endeksi",
    "Feature_Frequency_Ratio": "Frekans Oranı (f_HVR / f_baseline)",
    "Feature_Volume_Ratio": "Tidal Hacim Oranı (TVb_HVR / TVb_baseline)",
    "Feature_Strategy_Bias": "Ventilatuvar Strateji Önyargısı",
    "Feature_Metabolic_Cost": "Metabolik Maliyet (VCO2 oranı)",
    "Feature_Ventilation_Efficiency": "Ventilasyon Verimliliği (MVb/VCO2)",
    "Feature_Post_Response": "Post-HVR Yanıt (MVb_post - baseline)",
    "Feature_Plasticity_Persistence": "Plastisite Kalıcılığı",
    "Feature_VAH_Evidence": "VAH Kanıtı (normoksi/baseline)",
}

RAW_PARAMS = ["f", "TVb", "MVb", "VCO2"]
PARAM_LABELS = {
    "f": "Solunum Frekansı (f, breath/min)",
    "TVb": "Tidal Hacim (TVb, mL)",
    "MVb": "Dakika Ventilasyonu (MVb, mL/min)",
    "VCO2": "CO₂ Üretimi (VCO2, mL/min)",
}


# ---------------------------------------------------------------------------
# Mevcut görselleştirmeler (güncellenmiş)
# ---------------------------------------------------------------------------

def plot_feature_boxplots(df: pd.DataFrame, output_dir: Path) -> None:
    """Her öznitelik için grup bazlı boxplot üretir."""
    feature_cols = [c for c in df.columns if c.startswith("Feature_")]

    for feature in feature_cols:
        if feature not in df.columns:
            continue

        fig, ax = plt.subplots(figsize=(10, 5))
        sns.boxplot(data=df, x="Group", y=feature, ax=ax, hue="Group", palette="Set3", legend=False)
        sns.stripplot(
            data=df, x="Group", y=feature, ax=ax,
            color=".25", alpha=0.6, size=4,
        )
        ax.set_title(FEATURE_LABELS.get(feature, feature))
        ax.set_xlabel("Grup")
        ax.set_ylabel(FEATURE_LABELS.get(feature, feature))
        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()
        fig.savefig(output_dir / f"boxplot_{feature}.png", dpi=150, bbox_inches="tight")
        plt.close()


def plot_correlation_heatmap(df: pd.DataFrame, output_dir: Path) -> None:
    """Öznitelikler arası korelasyon matrisi."""
    feature_cols = [c for c in df.columns if c.startswith("Feature_")]
    if not feature_cols:
        return

    labels = [FEATURE_LABELS.get(c, c.replace("Feature_", ""))[:25] for c in feature_cols]

    fig, ax = plt.subplots(figsize=(10, 8))
    corr = df[feature_cols].corr()
    sns.heatmap(
        corr,
        annot=True,
        fmt=".2f",
        cmap="RdBu_r",
        center=0,
        xticklabels=labels,
        yticklabels=labels,
        ax=ax,
        annot_kws={"size": 8},
    )
    ax.set_title("Mekanizmik Öznitelik Korelasyon Matrisi")
    plt.xticks(rotation=45, ha="right")
    plt.yticks(rotation=0)
    plt.tight_layout()
    fig.savefig(output_dir / "correlation_heatmap.png", dpi=150, bbox_inches="tight")
    plt.close()


def plot_pca_groups(df: pd.DataFrame, output_dir: Path) -> None:
    """Özniteliklerin PCA ile gruplara göre dağılımı."""
    feature_cols = [c for c in df.columns if c.startswith("Feature_")]
    if not feature_cols or "Group" not in df.columns:
        return

    X = df[feature_cols].dropna()
    if len(X) < 3:
        return

    valid_idx = X.index
    groups = df.loc[valid_idx, "Group"]

    X_scaled = StandardScaler().fit_transform(X)
    pca = PCA(n_components=2)
    components = pca.fit_transform(X_scaled)

    fig, ax = plt.subplots(figsize=(8, 7))
    scatter = ax.scatter(
        components[:, 0],
        components[:, 1],
        c=pd.Categorical(groups).codes,
        cmap="tab10",
        alpha=0.7,
        s=60,
    )
    ax.set_xlabel(f"PC1 ({pca.explained_variance_ratio_[0]:.1%} varyans)")
    ax.set_ylabel(f"PC2 ({pca.explained_variance_ratio_[1]:.1%} varyans)")
    ax.set_title("Mekanizmik Öznitelikler - PCA")

    legend_labels = groups.unique()
    handles = [
        plt.Line2D([0], [0], marker="o", color="w", markerfacecolor=plt.cm.tab10(i / 10), label=g)
        for i, g in enumerate(legend_labels)
    ]
    ax.legend(handles=handles, title="Grup")
    plt.tight_layout()
    fig.savefig(output_dir / "pca_groups.png", dpi=150, bbox_inches="tight")
    plt.close()


def plot_feature_summary_panel(df: pd.DataFrame, output_dir: Path) -> None:
    """Ana 4 özniteliğin tek panelde özet görseli."""
    main_features = [
        "Feature_MVb_Response",
        "Feature_Central_Plasticity",
        "Feature_Strategy_Bias",
        "Feature_Plasticity_Persistence",
    ]
    present = [f for f in main_features if f in df.columns]
    if len(present) < 2:
        return

    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    axes = axes.flatten()

    for i, feature in enumerate(present[:4]):
        ax = axes[i]
        sns.boxplot(data=df, x="Group", y=feature, ax=ax, hue="Group", palette="Set3", legend=False)
        ax.set_title(FEATURE_LABELS.get(feature, feature), fontsize=10)
        ax.tick_params(axis="x", rotation=45)
        plt.setp(ax.get_xticklabels(), rotation=45, ha="right")

    plt.suptitle("Mekanizmik Bulgular - Ana Öznitelikler", fontsize=14, y=1.02)
    plt.tight_layout()
    fig.savefig(output_dir / "summary_panel.png", dpi=150, bbox_inches="tight")
    plt.close()


# ---------------------------------------------------------------------------
# YENİ: Protokol ispatı bar grafikleri (SD hata barları)
# ---------------------------------------------------------------------------

def plot_protocol_bars(df_long: pd.DataFrame, output_dir: Path) -> None:
    """
    Her grup × her parametre için faz bazlı bar chart.
    Hata barı = SD (Standart Sapma) — protokol ispatı için.
    """
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    for param in RAW_PARAMS:
        param_data = df_long[df_long["Parameter"] == param].copy()
        if param_data.empty:
            continue

        groups = param_data["Group"].unique()
        n_groups = len(groups)
        cols = min(4, n_groups)
        rows = (n_groups + cols - 1) // cols

        fig, axes = plt.subplots(rows, cols, figsize=(4 * cols, 4 * rows), squeeze=False)
        axes = axes.flatten()

        for i, group in enumerate(sorted(groups)):
            ax = axes[i]
            gdata = param_data[param_data["Group"] == group]

            stats = gdata.groupby("Phase")["Value"].agg(["mean", "std"]).reindex(
                gdata["Phase"].unique()
            )

            bars = ax.bar(
                range(len(stats)),
                stats["mean"],
                yerr=stats["std"],
                capsize=5,
                color=sns.color_palette("Set3", len(stats)),
                edgecolor="black",
                linewidth=0.5,
            )
            ax.set_xticks(range(len(stats)))
            ax.set_xticklabels(stats.index, rotation=30, ha="right", fontsize=8)
            ax.set_title(group, fontsize=10)
            ax.set_ylabel(PARAM_LABELS.get(param, param), fontsize=8)

        for j in range(i + 1, len(axes)):
            axes[j].set_visible(False)

        fig.suptitle(
            f"Protokol İspatı: {PARAM_LABELS.get(param, param)} (Hata barı = SD)",
            fontsize=12, y=1.02,
        )
        plt.tight_layout()
        fig.savefig(output_dir / f"protocol_bars_{param}.png", dpi=150, bbox_inches="tight")
        plt.close()


# ---------------------------------------------------------------------------
# YENİ: İlaç karşılaştırma grafikleri (SEM hata barları)
# ---------------------------------------------------------------------------

def plot_drug_comparison(df_features: pd.DataFrame, output_dir: Path) -> None:
    """
    Feature bazlı gruplar arası karşılaştırma.
    Hata barı = SEM (Standart Hata) — ilaç karşılaştırması için.
    """
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    feature_cols = [c for c in df_features.columns if c.startswith("Feature_")]

    for feature in feature_cols:
        sub = df_features[["Group", feature]].dropna()
        if sub.empty:
            continue

        stats = sub.groupby("Group")[feature].agg(["mean", "sem"])
        stats = stats.sort_values("mean", ascending=False)

        fig, ax = plt.subplots(figsize=(10, 5))
        bars = ax.bar(
            range(len(stats)),
            stats["mean"],
            yerr=stats["sem"],
            capsize=5,
            color=sns.color_palette("Set2", len(stats)),
            edgecolor="black",
            linewidth=0.5,
        )
        ax.set_xticks(range(len(stats)))
        ax.set_xticklabels(stats.index, rotation=45, ha="right")
        ax.set_ylabel(FEATURE_LABELS.get(feature, feature))
        ax.set_title(f"{FEATURE_LABELS.get(feature, feature)} (Hata barı = SEM)")
        ax.axhline(y=0, color="gray", linestyle="--", alpha=0.5)
        plt.tight_layout()
        fig.savefig(output_dir / f"drug_comparison_{feature}.png", dpi=150, bbox_inches="tight")
        plt.close()


# ---------------------------------------------------------------------------
# YENİ: Mekanizma Ekseni PCA
# ---------------------------------------------------------------------------

def plot_pca_mechanisms(df: pd.DataFrame, output_dir: Path) -> None:
    """PCA scatter — Mechanism_Axis renklendirmeli (Plasticity / Inflammation / Control)."""
    feature_cols = [c for c in df.columns if c.startswith("Feature_")]
    if not feature_cols or "Mechanism_Axis" not in df.columns:
        return

    X = df[feature_cols].dropna()
    if len(X) < 3:
        return

    valid_idx = X.index
    mechanisms = df.loc[valid_idx, "Mechanism_Axis"]
    groups = df.loc[valid_idx, "Group"]

    X_scaled = StandardScaler().fit_transform(X)
    pca = PCA(n_components=2)
    components = pca.fit_transform(X_scaled)

    color_map = {"Control": "#4DAF4A", "Plasticity": "#E41A1C", "Inflammation": "#377EB8"}
    marker_map = {"Control": "o", "Plasticity": "^", "Inflammation": "s"}

    fig, ax = plt.subplots(figsize=(9, 7))

    for mech in mechanisms.unique():
        mask = mechanisms == mech
        ax.scatter(
            components[mask, 0],
            components[mask, 1],
            c=color_map.get(mech, "gray"),
            marker=marker_map.get(mech, "o"),
            alpha=0.7,
            s=70,
            label=mech,
            edgecolors="white",
            linewidth=0.5,
        )

    ax.set_xlabel(f"PC1 ({pca.explained_variance_ratio_[0]:.1%} varyans)")
    ax.set_ylabel(f"PC2 ({pca.explained_variance_ratio_[1]:.1%} varyans)")
    ax.set_title("Mekanizma Ekseni — PCA (Plastisite / İnflamasyon / Kontrol)")
    ax.legend(title="Mekanizma")
    plt.tight_layout()
    fig.savefig(output_dir / "pca_mechanisms.png", dpi=150, bbox_inches="tight")
    plt.close()


# ---------------------------------------------------------------------------
# YENİ: One-Way ANOVA Özet Isı Haritası
# ---------------------------------------------------------------------------

def plot_anova_heatmap(protocol_anova_csv: str, output_dir: Path) -> None:
    """
    Protokol doğrulama ANOVA sonuçlarını ısı haritası olarak gösterir.
    Satırlar = Grup, Sütunlar = Parametre, Hücre rengi = -log10(p).
    """
    output_dir = Path(output_dir)
    df = pd.read_csv(protocol_anova_csv)
    if df.empty:
        return

    # Pivot: Group × Parameter → p_value
    pivot_p = df.pivot(index="Group", columns="Parameter", values="p_value")
    pivot_sig = df.pivot(index="Group", columns="Parameter", values="Significant")

    # -log10(p) dönüşümü (görsel skalası için)
    log_p = -np.log10(pivot_p.clip(lower=1e-30))

    # Sıralama: akut gruplar üstte, kronik altta
    order = ["CON", "DMSO", "CSH_CON", "CSH_DMSO", "CSH_IBU", "CSH_IST", "CSH_KET", "CSH_SB"]
    order = [g for g in order if g in log_p.index]
    log_p = log_p.reindex(order)
    pivot_sig = pivot_sig.reindex(order)

    col_order = ["f", "TVb", "MVb", "VCO2"]
    col_order = [c for c in col_order if c in log_p.columns]
    log_p = log_p[col_order]
    pivot_sig = pivot_sig[col_order]

    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(
        log_p,
        annot=True,
        fmt=".1f",
        cmap="YlOrRd",
        ax=ax,
        linewidths=0.5,
        cbar_kws={"label": "-log₁₀(p)"},
    )

    # Anlamlı hücrelere yıldız ekle
    for i in range(len(log_p)):
        for j in range(len(col_order)):
            if pivot_sig.iloc[i, j] == "Yes":
                ax.text(j + 0.5, i + 0.75, "★", ha="center", va="center",
                        fontsize=14, color="white", fontweight="bold")

    ax.set_title("One-Way ANOVA: Faz Etkisi Anlamlılığı (★ = p < 0.05)\n"
                 "Değer = -log₁₀(p), yüksek = daha anlamlı", fontsize=11)
    ax.set_xlabel("Parametre")
    ax.set_ylabel("Grup")
    plt.tight_layout()
    fig.savefig(output_dir / "anova_protocol_heatmap.png", dpi=150, bbox_inches="tight")
    plt.close()


# ---------------------------------------------------------------------------
# YENİ: Two-Way ANOVA İnteraksiyon Çizgi Grafikleri
# ---------------------------------------------------------------------------

def plot_twoway_interaction(df_long: pd.DataFrame, output_dir: Path) -> None:
    """
    Two-Way ANOVA interaksiyon grafikleri: Group × Phase çizgi grafikleri.
    Her parametre ve protokol için ayrı grafik.
    """
    output_dir = Path(output_dir)

    for protocol in ["Acute", "Chronic"]:
        pdata = df_long[df_long["Protocol"] == protocol]
        if pdata.empty:
            continue

        for param in RAW_PARAMS:
            sub = pdata[pdata["Parameter"] == param]
            if sub.empty:
                continue

            # Grup × Faz ortalaması ve SEM
            stats = sub.groupby(["Group", "Phase"])["Value"].agg(["mean", "sem"]).reset_index()

            fig, ax = plt.subplots(figsize=(10, 6))

            groups = sorted(stats["Group"].unique())
            colors = sns.color_palette("Set2", len(groups))
            markers = ["o", "s", "^", "D", "v", "P", "X", "*"]

            for idx, group in enumerate(groups):
                gdata = stats[stats["Group"] == group]
                phases = gdata["Phase"].values
                means = gdata["mean"].values
                sems = gdata["sem"].values

                ax.errorbar(
                    phases, means, yerr=sems,
                    marker=markers[idx % len(markers)],
                    color=colors[idx],
                    label=group,
                    linewidth=2,
                    markersize=8,
                    capsize=4,
                )

            ax.set_xlabel("Faz (Zaman Noktası)")
            ax.set_ylabel(PARAM_LABELS.get(param, param))
            ax.set_title(
                f"Two-Way ANOVA İnteraksiyon: {PARAM_LABELS.get(param, param)}\n"
                f"Protokol: {protocol} — Grup × Faz (hata barı = SEM)",
                fontsize=11,
            )
            ax.legend(title="Grup", bbox_to_anchor=(1.05, 1), loc="upper left")
            ax.grid(True, alpha=0.3)
            plt.tight_layout()
            fig.savefig(
                output_dir / f"twoway_interaction_{protocol.lower()}_{param}.png",
                dpi=150, bbox_inches="tight",
            )
            plt.close()


# ---------------------------------------------------------------------------
# Feature-level LMM Forest Plot (β Katsayıları)
# ---------------------------------------------------------------------------

def plot_glmm_forest(glmm_dir: str, output_dir: Path) -> None:
    """
    Feature-level LMM β katsayılarını forest plot olarak gösterir.
    Her feature için ilaç gruplarının etkisi (Intercept hariç).
    """
    import glob as glob_mod

    output_dir = Path(output_dir)
    glmm_files = sorted(glob_mod.glob(f"{glmm_dir}/lmm_feature_Feature_*.csv"))
    if not glmm_files:
        glmm_files = sorted(glob_mod.glob(f"{glmm_dir}/glmm_Feature_*.csv"))
    if not glmm_files:
        return

    # Tüm feature-level LMM sonuçlarını birleştir
    all_rows = []
    for f in glmm_files:
        df = pd.read_csv(f)
        # Sadece grup katsayılarını al (Intercept ve Group_Var hariç)
        mask = ~df["Parameter"].isin(["Intercept", "Group_Var"])
        all_rows.append(df[mask])

    if not all_rows:
        return
    combined = pd.concat(all_rows, ignore_index=True)

    # Feature başına ayrı forest plot
    for feature in combined["Feature"].unique():
        fdata = combined[combined["Feature"] == feature].copy()
        if fdata.empty:
            continue

        fdata = fdata.sort_values("Coef")
        fdata["CI_low"] = fdata["Coef"] - 1.96 * fdata["StdErr"]
        fdata["CI_high"] = fdata["Coef"] + 1.96 * fdata["StdErr"]

        fig, ax = plt.subplots(figsize=(10, max(4, len(fdata) * 0.6)))

        y_pos = range(len(fdata))
        colors = ["#E41A1C" if p < 0.05 else "#999999" for p in fdata["P_value"]]

        ax.hlines(y_pos, fdata["CI_low"], fdata["CI_high"], colors=colors, linewidth=2)
        ax.scatter(fdata["Coef"], y_pos, c=colors, s=80, zorder=5, edgecolors="black", linewidth=0.5)
        ax.axvline(x=0, color="black", linestyle="--", alpha=0.5)

        ax.set_yticks(list(y_pos))
        ax.set_yticklabels(fdata["Parameter"].values)
        ax.set_xlabel("β Katsayısı (95% CI)")

        feature_label = FEATURE_LABELS.get(feature, feature.replace("Feature_", ""))
        ax.set_title(
            f"Feature-level LMM Forest Plot: {feature_label}\n"
            f"Kırmızı = p < 0.05, Gri = anlamsız | Referans: CON grubu",
            fontsize=11,
        )
        ax.grid(True, axis="x", alpha=0.3)
        plt.tight_layout()
        fig.savefig(
            output_dir / f"lmm_feature_forest_{feature}.png",
            dpi=150, bbox_inches="tight",
        )
        plt.close()


# ---------------------------------------------------------------------------
# YENİ: Strategy Bias — Mekanizma Ekseni Karşılaştırması
# ---------------------------------------------------------------------------

def plot_strategy_bias_mechanisms(df: pd.DataFrame, output_dir: Path) -> None:
    """
    Strategy_Bias değerlerini Mechanism_Axis bazında violin + strip plot.
    """
    output_dir = Path(output_dir)
    if "Feature_Strategy_Bias" not in df.columns or "Mechanism_Axis" not in df.columns:
        return

    sub = df[["Group", "Mechanism_Axis", "Feature_Strategy_Bias"]].dropna()
    if sub.empty:
        return

    color_map = {"Control": "#4DAF4A", "Plasticity": "#E41A1C", "Inflammation": "#377EB8"}

    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    # Sol panel: Mekanizma ekseni bazında
    ax1 = axes[0]
    order = ["Control", "Plasticity", "Inflammation"]
    order = [m for m in order if m in sub["Mechanism_Axis"].unique()]
    palette = [color_map[m] for m in order]

    sns.violinplot(data=sub, x="Mechanism_Axis", y="Feature_Strategy_Bias",
                   order=order, palette=palette, ax=ax1, inner=None, alpha=0.3)
    sns.stripplot(data=sub, x="Mechanism_Axis", y="Feature_Strategy_Bias",
                  order=order, palette=palette, ax=ax1, size=6, alpha=0.7)
    ax1.axhline(y=0, color="gray", linestyle="--", alpha=0.5)
    ax1.set_title("Strateji Eğilimi: Mekanizma Ekseni\n(>0 = frekans stratejisi, <0 = hacim stratejisi)")
    ax1.set_ylabel("Strategy Bias (Strateji Önyargısı)")
    ax1.set_xlabel("Mekanizma Ekseni")

    # Sağ panel: Tüm gruplar, mekanizma renginde
    ax2 = axes[1]
    group_order = ["CON", "DMSO", "CSH_CON", "CSH_DMSO", "CSH_IBU", "CSH_IST", "CSH_KET", "CSH_SB"]
    group_order = [g for g in group_order if g in sub["Group"].unique()]

    # Grup → mekanizma rengi eşleştirme
    group_colors = []
    for g in group_order:
        mech = sub[sub["Group"] == g]["Mechanism_Axis"].iloc[0]
        group_colors.append(color_map.get(mech, "gray"))

    sns.boxplot(data=sub, x="Group", y="Feature_Strategy_Bias",
                order=group_order, palette=group_colors, ax=ax2)
    sns.stripplot(data=sub, x="Group", y="Feature_Strategy_Bias",
                  order=group_order, color=".25", alpha=0.5, size=4, ax=ax2)
    ax2.axhline(y=0, color="gray", linestyle="--", alpha=0.5)
    ax2.set_title("Strateji Eğilimi: Grup Detay\n(renk = mekanizma ekseni)")
    ax2.set_ylabel("Strategy Bias")
    ax2.tick_params(axis="x", rotation=45)
    plt.setp(ax2.get_xticklabels(), rotation=45, ha="right")

    # Mekanizma legend
    from matplotlib.patches import Patch
    legend_elements = [Patch(facecolor=color_map[m], label=m) for m in order]
    ax2.legend(handles=legend_elements, title="Mekanizma", loc="upper right")

    plt.suptitle("Ventilatuvar Strateji Analizi (Strategy Bias)", fontsize=13, y=1.02)
    plt.tight_layout()
    fig.savefig(output_dir / "strategy_bias_mechanisms.png", dpi=150, bbox_inches="tight")
    plt.close()


# ---------------------------------------------------------------------------
# Kümeleme görselleştirmeleri (mevcut)
# ---------------------------------------------------------------------------

def plot_elbow(inertias: dict[int, float], output_dir: Path, suggested_k: int | None = None) -> None:
    """Elbow eğrisi: k vs inertia."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    ks = sorted(inertias.keys())
    vals = [inertias[k] for k in ks]
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.plot(ks, vals, "bo-", linewidth=2, markersize=8)
    if suggested_k is not None:
        ax.axvline(suggested_k, color="red", linestyle="--", alpha=0.7, label=f"Önerilen k={suggested_k}")
        ax.legend()
    ax.set_xlabel("Küme Sayısı (k)")
    ax.set_ylabel("Inertia")
    ax.set_title("Elbow Metodu - Optimal Küme Sayısı")
    plt.tight_layout()
    fig.savefig(output_dir / "elbow_curve.png", dpi=150, bbox_inches="tight")
    plt.close()


def plot_clustering_results(
    df: pd.DataFrame,
    feature_cols: list,
    output_dir: Path,
) -> None:
    """K-Means sonuçlarının PCA üzerinde dağılımı (fenotip renklendirmeli)."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    valid = df.dropna(subset=["Phenotype"])
    if valid.empty or "Phenotype" not in df.columns:
        return
    available = [c for c in feature_cols if c in valid.columns]
    if len(available) < 2:
        return
    X = valid[available].apply(pd.to_numeric, errors="coerce").dropna()
    if len(X) < 3:
        return
    valid_idx = X.index
    phenotypes = valid.loc[valid_idx, "Phenotype"].astype(int)
    X_scaled = StandardScaler().fit_transform(X)
    pca = PCA(n_components=2)
    components = pca.fit_transform(X_scaled)
    fig, ax = plt.subplots(figsize=(8, 7))
    scatter = ax.scatter(
        components[:, 0],
        components[:, 1],
        c=phenotypes,
        cmap="tab10",
        alpha=0.7,
        s=60,
    )
    ax.set_xlabel(f"PC1 ({pca.explained_variance_ratio_[0]:.1%} varyans)")
    ax.set_ylabel(f"PC2 ({pca.explained_variance_ratio_[1]:.1%} varyans)")
    ax.set_title("K-Means Kümeleme - Fenotip Dağılımı (PCA)")
    plt.colorbar(scatter, ax=ax, label="Fenotip")
    plt.tight_layout()
    fig.savefig(output_dir / "clustering_pca.png", dpi=150, bbox_inches="tight")
    plt.close()


def plot_group_phenotype_heatmap(
    count_table: pd.DataFrame,
    output_dir: Path,
    title: str = "Grup x Fenotip Yoğunluk",
) -> None:
    """Grup x Fenotip heatmap (denek sayıları)."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    plot_df = count_table.drop(columns=["Toplam"], errors="ignore")
    if plot_df.empty:
        return
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(
        plot_df,
        annot=True,
        fmt=".0f",
        cmap="YlOrRd",
        ax=ax,
    )
    ax.set_title(title)
    ax.set_xlabel("Fenotip")
    ax.set_ylabel("Grup")
    plt.xticks(rotation=0)
    plt.tight_layout()
    fig.savefig(output_dir / "group_phenotype_heatmap.png", dpi=150, bbox_inches="tight")
    plt.close()


# ---------------------------------------------------------------------------
# Ana görselleştirme fonksiyonu
# ---------------------------------------------------------------------------

def generate_all_visualizations(
    df_features: pd.DataFrame,
    output_dir: Path,
    df_long: pd.DataFrame | None = None,
) -> None:
    """Tüm görselleştirmeleri üretir."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    plot_feature_boxplots(df_features, output_dir)
    plot_correlation_heatmap(df_features, output_dir)
    plot_pca_groups(df_features, output_dir)
    plot_pca_mechanisms(df_features, output_dir)
    plot_feature_summary_panel(df_features, output_dir)
    plot_drug_comparison(df_features, output_dir)

    if df_long is not None:
        plot_protocol_bars(df_long, output_dir)

    print(f"Görseller kaydedildi: {output_dir}")
