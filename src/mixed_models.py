"""Feature-level linear mixed models: Feature ~ Group + (1|Subject)."""
import warnings

import numpy as np
import pandas as pd
from statsmodels.regression.mixed_linear_model import MixedLM

warnings.filterwarnings("ignore", message=".*Hessian.*", category=UserWarning)
warnings.filterwarnings("ignore", message=".*boundary.*", category=UserWarning)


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


def run_glmm(df: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """
    Her öznitelik için MixedLM: Feature ~ C(Group) + (1|Subject).
    Function name is kept for backward compatibility with older tests/scripts.
    Returns: {feature: summary DataFrame}
    """
    results = {}

    for feature in FEATURE_COLUMNS:

        if feature not in df.columns:
            continue

        sub = df[["Subject", "Group", feature]].copy()
        sub[feature] = pd.to_numeric(sub[feature], errors="coerce")
        sub = sub.dropna()

        if sub.empty or sub[feature].nunique() < 2:
            continue

        exog = pd.get_dummies(sub["Group"], drop_first=True, dtype=float)
        exog.insert(0, "Intercept", 1.0)
        groups = sub["Subject"].astype("category").cat.codes

        try:
            model = MixedLM(sub[feature].values, exog.values, groups=groups)
            fit = model.fit(method="lbfgs", maxiter=200)
        except Exception:
            continue

        summary_df = _extract_glmm_summary(fit, exog.columns.tolist(), feature)
        results[feature] = summary_df

    return results


def _extract_glmm_summary(fit, param_names: list, feature: str) -> pd.DataFrame:
    """GLMM sonuçlarını DataFrame'e çevir."""
    rows = []
    for i, name in enumerate(param_names):
        if i < len(fit.fe_params):
            coef = fit.fe_params[i]
            se = fit.bse_fe[i] if i < len(fit.bse_fe) else float("nan")
            z = fit.tvalues[i] if i < len(fit.tvalues) else float("nan")
            p = fit.pvalues[i] if i < len(fit.pvalues) else float("nan")
            rows.append({
                "Parameter": name,
                "Coef": coef,
                "StdErr": se,
                "z": z,
                "P_value": p,
                "Feature": feature,
            })
    cov_re = getattr(fit, "cov_re", None)
    group_var = float("nan")
    if cov_re is not None:
        arr = np.asarray(cov_re)
        group_var = float(arr.flat[0]) if arr.size > 0 else float("nan")

    rows.append({
        "Parameter": "Group_Var",
        "Coef": group_var,
        "StdErr": float("nan"),
        "z": float("nan"),
        "P_value": float("nan"),
        "Feature": feature,
    })
    return pd.DataFrame(rows)
