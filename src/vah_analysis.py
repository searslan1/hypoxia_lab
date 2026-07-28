"""VAH (ventilatuvar aklimatizasyon) analizi — danışman çerçevesi.

Danışman görüşmesindeki karşılaştırma mantığı:

  VAH kanıtı = akut kontrol grubu ile kronik grubun EŞLEŞEN GAZ KOŞULLARINDA
  karşılaştırılması. Baseline'lar kullanılmaz (akut baseline %21, kronik
  baseline %10 — eşdeğer değil).

  Eşleşen çiftler:
    Akut HVR        (%10 O2)  <->  CHVR       (%10 O2)
    Post-akut HVR   (%21 O2)  <->  Pre-CHVR   (%21 O2)

Akut ve kronik hayvanlar FARKLI sıçanlardır; bu nedenle bu karşılaştırma
gruplar arasıdır (bağımsız örneklem), tekrarlı ölçüm değildir.

İlaç etkisi ise kronik gruplar içinde CSH_CON referansıyla değerlendirilir.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from statsmodels.stats.multitest import multipletests


RAW_PARAMS = ["MVb", "f", "TVb", "VCO2"]

# Danışmanın eşleşen gaz koşulu çiftleri.
# (akut faz, kronik faz, gaz, insan-okunur ad)
MATCHED_PAIRS = [
    ("hvr", "hypoxia_response", "%10 O2", "Hipoksik yanıt"),
    ("post", "normoxia_response", "%21 O2", "Normoksik yanıt"),
]

ACUTE_REFERENCE = "CON"
CHRONIC_REFERENCE = "CSH_CON"

# Danışman akut DMSO grubunu iptal etti (transkript).
ACUTE_GROUPS_DEFAULT = ["CON"]
CHRONIC_GROUPS = ["CSH_CON", "CSH_DMSO", "CSH_IST", "CSH_SB", "CSH_KET", "CSH_IBU"]


@dataclass(frozen=True)
class VAHResults:
    """VAH analizi çıktı tabloları."""

    vah_contrasts: pd.DataFrame       # akut <-> kronik, eşleşen gaz koşulları
    descriptives: pd.DataFrame        # her hücre için ortalama/SD/SEM/n


def run_vah_analysis(
    df_long: pd.DataFrame,
    acute_groups: list[str] | None = None,
    chronic_reference: str = CHRONIC_REFERENCE,
) -> VAHResults:
    """
    Danışman çerçevesinde VAH analizi.

    Akut kontrol grubu ile kronik referans grubu, eşleşen gaz koşullarında
    bağımsız örneklem t-testi (Welch) ile karşılaştırılır.
    """
    if acute_groups is None:
        acute_groups = ACUTE_GROUPS_DEFAULT

    descriptives = _build_descriptives(df_long)
    vah_rows = []

    for parameter in RAW_PARAMS:
        for acute_phase, chronic_phase, gas, label in MATCHED_PAIRS:
            for acute_group in acute_groups:
                acute_vals = _cell_values(
                    df_long, "Acute", acute_group, parameter, acute_phase
                )
                chronic_vals = _cell_values(
                    df_long, "Chronic", chronic_reference, parameter, chronic_phase
                )
                if len(acute_vals) < 2 or len(chronic_vals) < 2:
                    continue

                row = _welch_comparison(chronic_vals, acute_vals)
                row.update({
                    "parameter": parameter,
                    "comparison": "chronic_vs_acute",
                    "gas": gas,
                    "condition_label": label,
                    "acute_group": acute_group,
                    "acute_phase": acute_phase,
                    "chronic_group": chronic_reference,
                    "chronic_phase": chronic_phase,
                    "n_acute": len(acute_vals),
                    "n_chronic": len(chronic_vals),
                    "mean_acute": float(np.mean(acute_vals)),
                    "mean_chronic": float(np.mean(chronic_vals)),
                })
                vah_rows.append(row)

    vah = pd.DataFrame(vah_rows)
    vah = _adjust_pvalues(vah, group_cols=["parameter"])

    return VAHResults(vah_contrasts=vah, descriptives=descriptives)


def run_drug_vs_control_at_matched_phases(
    df_long: pd.DataFrame,
    chronic_reference: str = CHRONIC_REFERENCE,
) -> pd.DataFrame:
    """
    İlaç gruplarını CSH_CON ile aynı fazda karşılaştırır (körelme/blant testi).

    Bu, faz-içi mutlak düzey karşılaştırmasıdır — baseline'a göre değişim
    değil. Danışmanın two-way ANOVA ile kastettiği karşılaştırmaya karşılık
    gelir. Sıçan başına tek gözlem olduğu için bağımsız örneklem testi uygundur.
    """
    rows = []
    for parameter in RAW_PARAMS:
        for _, chronic_phase, gas, label in MATCHED_PAIRS:
            ref_vals = _cell_values(
                df_long, "Chronic", chronic_reference, parameter, chronic_phase
            )
            if len(ref_vals) < 2:
                continue

            for group in CHRONIC_GROUPS:
                if group == chronic_reference:
                    continue
                vals = _cell_values(df_long, "Chronic", group, parameter, chronic_phase)
                if len(vals) < 2:
                    continue

                row = _welch_comparison(vals, ref_vals)
                row.update({
                    "parameter": parameter,
                    "comparison": "drug_vs_chronic_control",
                    "gas": gas,
                    "condition_label": label,
                    "group": group,
                    "reference_group": chronic_reference,
                    "phase": chronic_phase,
                    "n_group": len(vals),
                    "n_reference": len(ref_vals),
                    "mean_group": float(np.mean(vals)),
                    "mean_reference": float(np.mean(ref_vals)),
                })
                rows.append(row)

    out = pd.DataFrame(rows)
    return _adjust_pvalues(out, group_cols=["parameter"])


def run_within_group_phase_change(df_long: pd.DataFrame) -> pd.DataFrame:
    """
    Her kronik grubun kendi baseline'ına göre faz değişimi.

    Bu, danışmanın gruplar arası karşılaştırmada kullanmadığı baseline'ı
    GRUP İÇİNDE kullanır — meşrudur, çünkü aynı hayvanın kendi referansıdır.
    Yanıtın yönünü (artış / ters dönüş) gösterir.

    Tekrarlı ölçüm olduğu için karma model kullanılır.
    """
    rows = []
    chronic = df_long[df_long["Protocol"] == "Chronic"]

    for parameter in RAW_PARAMS:
        sub = chronic[chronic["Parameter"] == parameter].copy()
        sub["Value"] = pd.to_numeric(sub["Value"], errors="coerce")
        sub = sub.dropna(subset=["Value"])

        for group in CHRONIC_GROUPS:
            g = sub[sub["Group"] == group]
            if g["Subject"].nunique() < 3:
                continue

            g = g.copy()
            g["Phase"] = pd.Categorical(
                g["Phase"],
                categories=["baseline", "normoxia_response", "hypoxia_response"],
                ordered=True,
            )
            try:
                fit = smf.mixedlm(
                    "Value ~ C(Phase, Treatment(reference='baseline'))",
                    data=g,
                    groups=g["Subject"],
                ).fit(reml=False, method="lbfgs", maxiter=500, disp=False)
            except Exception:
                continue

            baseline_mean = g[g["Phase"] == "baseline"]["Value"].mean()
            for term in fit.fe_params.index:
                if "Phase" not in term:
                    continue
                phase = _extract_phase_from_term(term)
                est = float(fit.fe_params[term])
                se = float(fit.bse_fe[term])
                rows.append({
                    "parameter": parameter,
                    "group": group,
                    "phase": phase,
                    "reference_phase": "baseline",
                    "estimate": est,
                    "std_error": se,
                    "ci_lower": est - 1.96 * se,
                    "ci_upper": est + 1.96 * se,
                    "p_value": float(fit.pvalues[term]),
                    "baseline_mean": float(baseline_mean),
                    "pct_change": float(est / baseline_mean * 100) if baseline_mean else np.nan,
                    "n_subjects": int(g["Subject"].nunique()),
                })

    out = pd.DataFrame(rows)
    return _adjust_pvalues(out, group_cols=["parameter"])


# --------------------------------------------------------------------------- #
# yardımcılar
# --------------------------------------------------------------------------- #


def _cell_values(
    df: pd.DataFrame, protocol: str, group: str, parameter: str, phase: str
) -> np.ndarray:
    sel = df[
        (df["Protocol"] == protocol)
        & (df["Group"] == group)
        & (df["Parameter"] == parameter)
        & (df["Phase"] == phase)
    ]
    return pd.to_numeric(sel["Value"], errors="coerce").dropna().to_numpy()


def _welch_comparison(a: np.ndarray, b: np.ndarray) -> dict:
    """Welch t-testi + Hedges' g etki büyüklüğü. a - b yönünde."""
    from scipy import stats

    t_stat, p_value = stats.ttest_ind(a, b, equal_var=False)
    na, nb = len(a), len(b)
    va, vb = a.var(ddof=1), b.var(ddof=1)

    diff = float(a.mean() - b.mean())
    se_diff = float(np.sqrt(va / na + vb / nb))

    # Welch serbestlik derecesi
    dof = (va / na + vb / nb) ** 2 / (
        (va / na) ** 2 / (na - 1) + (vb / nb) ** 2 / (nb - 1)
    )
    crit = stats.t.ppf(0.975, dof)

    # Hedges' g
    pooled_sd = np.sqrt(((na - 1) * va + (nb - 1) * vb) / (na + nb - 2))
    g = diff / pooled_sd if pooled_sd > 0 else np.nan
    correction = 1 - 3 / (4 * (na + nb) - 9) if (na + nb) > 3 else 1.0

    return {
        "estimate": diff,
        "std_error": se_diff,
        "ci_lower": diff - crit * se_diff,
        "ci_upper": diff + crit * se_diff,
        "t_value": float(t_stat),
        "df": float(dof),
        "p_value": float(p_value),
        "hedges_g": float(g * correction) if np.isfinite(g) else np.nan,
    }


def _extract_phase_from_term(term: str) -> str:
    for phase in ("normoxia_response", "hypoxia_response"):
        if phase in term:
            return phase
    return term


def _adjust_pvalues(df: pd.DataFrame, group_cols: list[str]) -> pd.DataFrame:
    if df.empty:
        return df
    df = df.copy()
    df["p_value_holm"] = np.nan
    for _, idx in df.groupby(group_cols).groups.items():
        pvals = df.loc[idx, "p_value"].astype(float)
        valid = pvals.notna()
        if valid.any():
            df.loc[pvals[valid].index, "p_value_holm"] = multipletests(
                pvals[valid], method="holm"
            )[1]
    return df


def _build_descriptives(df_long: pd.DataFrame) -> pd.DataFrame:
    d = df_long.copy()
    d["Value"] = pd.to_numeric(d["Value"], errors="coerce")
    out = (
        d.dropna(subset=["Value"])
        .groupby(["Protocol", "Group", "Parameter", "Phase"])["Value"]
        .agg(n="size", mean="mean", sd="std")
        .reset_index()
    )
    out["sem"] = out["sd"] / np.sqrt(out["n"])
    return out.round(4)
