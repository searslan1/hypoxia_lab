import pandas as pd
import numpy as np
import statsmodels.api as sm
from statsmodels.formula.api import ols
from statsmodels.stats.multicomp import pairwise_tukeyhsd, MultiComparison


FEATURE_COLUMNS = [
    "Feature_MVb_Response",
    "Feature_Central_Plasticity",
    "Feature_Frequency_Ratio",
    "Feature_Volume_Ratio",
    "Feature_Strategy_Bias",
    "Feature_Metabolic_Cost",
    "Feature_Ventilation_Efficiency",
    "Feature_Post_Response",
    "Feature_Plasticity_Persistence",
    "Feature_VAH_Evidence",
]


# ---------------------------------------------------------------------------
# 1. Mevcut: Gruplar arası One-Way ANOVA (feature bazlı)
# ---------------------------------------------------------------------------

def run_anova(df):

    results = {}

    for feature in FEATURE_COLUMNS:

        if feature not in df.columns:
            continue

        sub = df[["Group", feature]].copy()
        sub[feature] = pd.to_numeric(sub[feature], errors="coerce")
        sub = sub.dropna()

        if sub.empty or sub[feature].nunique() < 2:
            continue

        model = ols(f"Q('{feature}') ~ C(Group)", data=sub).fit()

        anova_table = sm.stats.anova_lm(model, typ=2)

        results[feature] = anova_table

    return results


# ---------------------------------------------------------------------------
# 2. Tukey HSD post-hoc
# ---------------------------------------------------------------------------

def run_posthoc(df):
    """Pairwise Tukey HSD post-hoc tests. Returns dict of DataFrames per feature."""
    results = {}

    for feature in FEATURE_COLUMNS:

        if feature not in df.columns:
            continue

        sub = df[["Group", feature]].copy()
        sub[feature] = pd.to_numeric(sub[feature], errors="coerce")
        sub = sub.dropna()

        if sub.empty or sub[feature].nunique() < 2:
            continue

        tukey = pairwise_tukeyhsd(
            endog=sub[feature],
            groups=sub["Group"],
            alpha=0.05,
        )

        tbl = tukey._results_table.data
        results[feature] = pd.DataFrame(tbl[1:], columns=tbl[0])

    return results


# ---------------------------------------------------------------------------
# 3. YENİ: Protokol İspatı — Grup-içi One-Way ANOVA (zaman noktaları)
# ---------------------------------------------------------------------------

RAW_PARAMS = ["f", "TVb", "MVb", "VCO2"]


def run_protocol_validation_anova(df_long: pd.DataFrame) -> pd.DataFrame:
    """
    Her grup × her parametre için One-Way ANOVA: Value ~ C(Phase)

    Amaç: "Bu gruptaki hayvanlar zaman noktaları arasında anlamlı fark gösteriyor mu?"
    Protokolün çalıştığını kanıtlar.

    Parameters
    ----------
    df_long : long-format DataFrame (build_long_dataset çıktısı)
              Sütunlar: Subject, Group, Protocol, Parameter, Phase, Value

    Returns
    -------
    DataFrame: Group | Protocol | Parameter | F | p_value | Significant
    """
    rows = []

    for group in df_long["Group"].unique():
        for param in RAW_PARAMS:
            sub = df_long[
                (df_long["Group"] == group) & (df_long["Parameter"] == param)
            ].copy()
            sub["Value"] = pd.to_numeric(sub["Value"], errors="coerce")
            sub = sub.dropna(subset=["Value"])

            if sub.empty or sub["Phase"].nunique() < 2:
                continue

            try:
                model = ols("Value ~ C(Phase)", data=sub).fit()
                table = sm.stats.anova_lm(model, typ=2)
                f_val = table.loc["C(Phase)", "F"]
                p_val = table.loc["C(Phase)", "PR(>F)"]
            except Exception:
                continue

            protocol = sub["Protocol"].iloc[0]

            rows.append({
                "Group": group,
                "Protocol": protocol,
                "Parameter": param,
                "F": round(f_val, 4),
                "p_value": p_val,
                "Significant": "Yes" if p_val < 0.05 else "No",
            })

    return pd.DataFrame(rows)


# ---------------------------------------------------------------------------
# 4. YENİ: Two-Way ANOVA (Grup × Zaman interaksiyonu)
# ---------------------------------------------------------------------------

def run_twoway_anova(df_long: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """
    Her protokol (Akut/Kronik) ve parametre için Two-Way ANOVA:
    Value ~ C(Group) * C(Phase)

    Returns: {"Acute": DataFrame, "Chronic": DataFrame}
    """
    results = {}

    for protocol in ["Acute", "Chronic"]:
        rows = []

        proto_data = df_long[df_long["Protocol"] == protocol]

        for param in RAW_PARAMS:
            sub = proto_data[proto_data["Parameter"] == param].copy()
            sub["Value"] = pd.to_numeric(sub["Value"], errors="coerce")
            sub = sub.dropna(subset=["Value"])

            if sub.empty or sub["Group"].nunique() < 2 or sub["Phase"].nunique() < 2:
                continue

            try:
                model = ols("Value ~ C(Group) * C(Phase)", data=sub).fit()
                table = sm.stats.anova_lm(model, typ=2)
            except Exception:
                continue

            for source in table.index:
                if source == "Residual":
                    continue
                rows.append({
                    "Parameter": param,
                    "Source": source,
                    "SS": round(table.loc[source, "sum_sq"], 4),
                    "df": int(table.loc[source, "df"]),
                    "F": round(table.loc[source, "F"], 4),
                    "p_value": table.loc[source, "PR(>F)"],
                })

        if rows:
            results[protocol] = pd.DataFrame(rows)

    return results


# ---------------------------------------------------------------------------
# 5. YENİ: Bonferroni Post-Hoc
# ---------------------------------------------------------------------------

def run_posthoc_bonferroni(df, method="bonferroni"):
    """
    Bonferroni (veya Fisher's LSD) düzeltmeli pairwise post-hoc.

    Parameters
    ----------
    df : feature DataFrame (wide format)
    method : "bonferroni" veya "lsd" (Fisher's LSD)

    Returns
    -------
    dict: {feature: DataFrame}
    """
    # Fisher's LSD için düzeltme yok (fdr_bh en yakın alternatif)
    sm_method = "bonferroni" if method == "bonferroni" else "holm"

    results = {}

    for feature in FEATURE_COLUMNS:

        if feature not in df.columns:
            continue

        sub = df[["Group", feature]].copy()
        sub[feature] = pd.to_numeric(sub[feature], errors="coerce")
        sub = sub.dropna()

        if sub.empty or sub["Group"].nunique() < 2:
            continue

        try:
            mc = MultiComparison(sub[feature], sub["Group"])
            res = mc.allpairtest(sm.stats.ttest_ind, method=sm_method)
            tbl = res[0]
            # Extract table data
            data = tbl.data
            results[feature] = pd.DataFrame(data[1:], columns=data[0])
        except Exception:
            continue

    return results
