"""Repeated-measures linear mixed models for phase-response analyses."""

from __future__ import annotations

from dataclasses import dataclass
from math import erf, sqrt

import numpy as np
import pandas as pd
import patsy
import statsmodels.formula.api as smf
from statsmodels.stats.multitest import multipletests


RAW_PARAMS = ["f", "TVb", "MVb", "VCO2"]

PROTOCOL_CONFIG = {
    "Acute": {
        "group_reference": "CON",
        "groups": ["CON", "DMSO"],
        "phases": ["baseline", "hvr", "post"],
    },
    "Chronic": {
        "group_reference": "CSH_CON",
        "groups": ["CSH_CON", "CSH_DMSO", "CSH_IST", "CSH_SB", "CSH_KET", "CSH_IBU"],
        "phases": ["baseline", "normoxia_response", "hypoxia_response"],
    },
}


@dataclass(frozen=True)
class LMMResults:
    """Container for repeated-measures mixed model output tables."""

    fixed_effects: dict[tuple[str, str], pd.DataFrame]
    model_summary: pd.DataFrame
    phase_contrasts: pd.DataFrame
    interaction_contrasts: pd.DataFrame
    missing_report: pd.DataFrame


def run_repeated_measures_lmm(df_long: pd.DataFrame) -> LMMResults:
    """
    Fit Value ~ Group * Phase + (1|Subject) per protocol and parameter.

    Missing raw phase values are not imputed. Each model uses rows with
    non-missing Value, Subject, Group, Phase, Protocol, and Parameter.
    """
    fixed_effects = {}
    summary_rows = []
    phase_rows = []
    interaction_rows = []

    missing_report = build_lmm_missing_report(df_long)

    for protocol, config in PROTOCOL_CONFIG.items():
        proto_data = df_long[df_long["Protocol"] == protocol].copy()

        for parameter in RAW_PARAMS:
            sub = _prepare_model_data(proto_data, parameter, config)
            if not _has_enough_data(sub):
                continue

            fit = _fit_lmm(sub, config["group_reference"])
            if fit is None:
                summary_rows.append(_failed_summary_row(protocol, parameter, sub))
                continue

            fixed = _fixed_effects_table(fit, protocol, parameter, sub)
            fixed_effects[(protocol, parameter)] = fixed
            summary_rows.append(_summary_row(fit, protocol, parameter, sub))

            phase_rows.extend(_phase_contrasts(fit, protocol, parameter, config, sub))
            interaction_rows.extend(_interaction_contrasts(fit, protocol, parameter, config, sub))

    phase_contrasts = _adjust_contrast_pvalues(pd.DataFrame(phase_rows))
    interaction_contrasts = _adjust_contrast_pvalues(pd.DataFrame(interaction_rows))
    model_summary = pd.DataFrame(summary_rows)

    return LMMResults(
        fixed_effects=fixed_effects,
        model_summary=model_summary,
        phase_contrasts=phase_contrasts,
        interaction_contrasts=interaction_contrasts,
        missing_report=missing_report,
    )


def build_lmm_missing_report(df_long: pd.DataFrame) -> pd.DataFrame:
    """Count available observations per Group x Parameter x Phase."""
    rows = []
    for protocol, config in PROTOCOL_CONFIG.items():
        expected = 12
        for group in config["groups"]:
            for parameter in RAW_PARAMS:
                for phase in config["phases"]:
                    sub = df_long[
                        (df_long["Protocol"] == protocol)
                        & (df_long["Group"] == group)
                        & (df_long["Parameter"] == parameter)
                        & (df_long["Phase"] == phase)
                    ]
                    n_obs = pd.to_numeric(sub["Value"], errors="coerce").notna().sum()
                    rows.append({
                        "Protocol": protocol,
                        "Group": group,
                        "Parameter": parameter,
                        "Phase": phase,
                        "n_obs": int(n_obs),
                        "expected_n": expected,
                        "missing_n": int(expected - n_obs),
                        "has_missing": bool(n_obs < expected),
                    })
    return pd.DataFrame(rows)


def _prepare_model_data(
    proto_data: pd.DataFrame,
    parameter: str,
    config: dict,
) -> pd.DataFrame:
    sub = proto_data[
        (proto_data["Parameter"] == parameter)
        & (proto_data["Group"].isin(config["groups"]))
        & (proto_data["Phase"].isin(config["phases"]))
    ].copy()
    sub["Value"] = pd.to_numeric(sub["Value"], errors="coerce")
    sub = sub.dropna(subset=["Value", "Subject", "Group", "Phase"])
    sub["Group"] = pd.Categorical(sub["Group"], categories=config["groups"], ordered=True)
    sub["Phase"] = pd.Categorical(sub["Phase"], categories=config["phases"], ordered=True)
    return sub


def _has_enough_data(sub: pd.DataFrame) -> bool:
    return (
        not sub.empty
        and sub["Subject"].nunique() >= 2
        and sub["Group"].nunique() >= 2
        and sub["Phase"].nunique() >= 2
    )


def _fit_lmm(sub: pd.DataFrame, group_reference: str):
    formula = (
        "Value ~ "
        f"C(Group, Treatment(reference='{group_reference}'))"
        " * C(Phase, Treatment(reference='baseline'))"
    )
    model = smf.mixedlm(formula, data=sub, groups=sub["Subject"])
    for method in ("lbfgs", "powell", "cg"):
        try:
            return model.fit(reml=False, method=method, maxiter=500, disp=False)
        except Exception:
            continue
    return None


def _fixed_effects_table(fit, protocol: str, parameter: str, sub: pd.DataFrame) -> pd.DataFrame:
    params = fit.fe_params
    bse = fit.bse_fe
    pvalues = fit.pvalues.reindex(params.index)
    conf = fit.conf_int().reindex(params.index)

    rows = []
    for term in params.index:
        rows.append({
            "protocol": protocol,
            "parameter": parameter,
            "term": term,
            "coef": params[term],
            "std_error": bse[term],
            "z_value": _safe_z(params[term], bse[term]),
            "p_value": pvalues[term],
            "ci_lower": conf.loc[term, 0],
            "ci_upper": conf.loc[term, 1],
            "n_obs": int(len(sub)),
            "n_subjects": int(sub["Subject"].nunique()),
            "n_groups": int(sub["Group"].nunique()),
            "converged": bool(getattr(fit, "converged", False)),
        })
    return pd.DataFrame(rows)


def _summary_row(fit, protocol: str, parameter: str, sub: pd.DataFrame) -> dict:
    return {
        "protocol": protocol,
        "parameter": parameter,
        "n_obs": int(len(sub)),
        "n_subjects": int(sub["Subject"].nunique()),
        "n_groups": int(sub["Group"].nunique()),
        "converged": bool(getattr(fit, "converged", False)),
        "aic": fit.aic,
        "bic": fit.bic,
        "log_likelihood": fit.llf,
        "group_variance": _group_variance(fit),
    }


def _failed_summary_row(protocol: str, parameter: str, sub: pd.DataFrame) -> dict:
    return {
        "protocol": protocol,
        "parameter": parameter,
        "n_obs": int(len(sub)),
        "n_subjects": int(sub["Subject"].nunique()),
        "n_groups": int(sub["Group"].nunique()),
        "converged": False,
        "aic": np.nan,
        "bic": np.nan,
        "log_likelihood": np.nan,
        "group_variance": np.nan,
    }


def _phase_contrasts(fit, protocol: str, parameter: str, config: dict, sub: pd.DataFrame) -> list[dict]:
    rows = []
    for group in config["groups"]:
        for phase in config["phases"]:
            if phase == "baseline":
                continue
            row = _contrast_result(
                fit,
                sub,
                group,
                phase,
                group,
                "baseline",
            )
            row.update({
                "protocol": protocol,
                "parameter": parameter,
                "contrast_type": "phase_vs_baseline",
                "group": group,
                "reference_group": group,
                "phase": phase,
                "reference_phase": "baseline",
            })
            rows.append(row)
    return rows


def _interaction_contrasts(
    fit,
    protocol: str,
    parameter: str,
    config: dict,
    sub: pd.DataFrame,
) -> list[dict]:
    rows = []
    reference_group = config["group_reference"]
    for group in config["groups"]:
        if group == reference_group:
            continue
        for phase in config["phases"]:
            if phase == "baseline":
                continue
            row = _difference_in_differences(
                fit,
                sub,
                group,
                reference_group,
                phase,
                "baseline",
            )
            row.update({
                "protocol": protocol,
                "parameter": parameter,
                "contrast_type": "interaction_vs_reference",
                "group": group,
                "reference_group": reference_group,
                "phase": phase,
                "reference_phase": "baseline",
            })
            rows.append(row)
    return rows


def _contrast_result(
    fit,
    model_data: pd.DataFrame,
    group: str,
    phase: str,
    reference_group: str,
    reference_phase: str,
) -> dict:
    vector = _design_row(fit, model_data, group, phase) - _design_row(
        fit,
        model_data,
        reference_group,
        reference_phase,
    )
    return _estimate_from_vector(fit, vector)


def _difference_in_differences(
    fit,
    model_data: pd.DataFrame,
    group: str,
    reference_group: str,
    phase: str,
    reference_phase: str,
) -> dict:
    vector = (
        _design_row(fit, model_data, group, phase)
        - _design_row(fit, model_data, group, reference_phase)
        - _design_row(fit, model_data, reference_group, phase)
        + _design_row(fit, model_data, reference_group, reference_phase)
    )
    return _estimate_from_vector(fit, vector)


def _design_row(fit, model_data: pd.DataFrame, group: str, phase: str) -> np.ndarray:
    design_info = fit.model.data.design_info
    sample = pd.DataFrame({
        "Group": pd.Categorical([group], categories=model_data["Group"].cat.categories, ordered=True),
        "Phase": pd.Categorical([phase], categories=model_data["Phase"].cat.categories, ordered=True),
    })
    return np.asarray(patsy.build_design_matrices([design_info], sample)[0])[0]


def _estimate_from_vector(fit, vector: np.ndarray) -> dict:
    params = fit.fe_params.to_numpy()
    cov = fit.cov_params().loc[fit.fe_params.index, fit.fe_params.index].to_numpy()
    estimate = float(vector @ params)
    variance = float(vector @ cov @ vector.T)
    std_error = sqrt(variance) if variance >= 0 else np.nan
    z_value = _safe_z(estimate, std_error)
    p_value = _two_sided_normal_p(z_value)
    ci_lower = estimate - 1.96 * std_error if np.isfinite(std_error) else np.nan
    ci_upper = estimate + 1.96 * std_error if np.isfinite(std_error) else np.nan
    return {
        "estimate": estimate,
        "std_error": std_error,
        "z_value": z_value,
        "p_value": p_value,
        "ci_lower": ci_lower,
        "ci_upper": ci_upper,
        "converged": bool(getattr(fit, "converged", False)),
    }


def _adjust_contrast_pvalues(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return df

    df = df.copy()
    df["p_value_holm"] = np.nan
    for _, idx in df.groupby(["protocol", "parameter"]).groups.items():
        pvals = df.loc[idx, "p_value"].astype(float)
        valid = pvals.notna()
        if valid.any():
            adjusted = multipletests(pvals[valid], method="holm")[1]
            df.loc[pvals[valid].index, "p_value_holm"] = adjusted
    return df


def _safe_z(coef: float, std_error: float) -> float:
    if std_error == 0 or pd.isna(std_error):
        return np.nan
    return float(coef / std_error)


def _two_sided_normal_p(z_value: float) -> float:
    if pd.isna(z_value):
        return np.nan
    cdf = 0.5 * (1.0 + erf(abs(z_value) / sqrt(2.0)))
    return float(2.0 * (1.0 - cdf))


def _group_variance(fit) -> float:
    cov_re = getattr(fit, "cov_re", None)
    if cov_re is None:
        return np.nan
    arr = np.asarray(cov_re)
    return float(arr.flat[0]) if arr.size else np.nan
