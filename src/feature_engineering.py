import pandas as pd
import numpy as np


def _safe_div(a, b):
    """Division with protection against divide-by-zero."""
    return np.where(b == 0, np.nan, a / b)


def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Create physiologically meaningful ventilation features.
    Handles both Acute and Chronic protocols separately.

    Acute:  baseline(normoksi) → hvr(hipoksi) → post(normoksi)
    Chronic: baseline(hipoksi) → normoxia_response(normoksi) → hypoxia_response(hipoksi)
    """

    df = df.copy()

    is_acute = df["Protocol"] == "Acute"
    is_chronic = df["Protocol"] == "Chronic"

    # -------------------------------------------------
    # Helper: "response" and "challenge" columns
    # For Acute:  response phase = hvr, recovery = post
    # For Chronic: normoxia = normoxia_response, challenge = hypoxia_response
    # -------------------------------------------------

    # === 1. Ventilatory Response (MVb) ===

    # MVb yanıt büyüklüğü
    df["Feature_MVb_Response"] = np.nan
    df.loc[is_acute, "Feature_MVb_Response"] = (
        df.loc[is_acute, "MVb_hvr"] - df.loc[is_acute, "MVb_baseline"]
    )
    df.loc[is_chronic, "Feature_MVb_Response"] = (
        df.loc[is_chronic, "MVb_hypoxia_response"] - df.loc[is_chronic, "MVb_baseline"]
    )

    # Santral plastisite endeksi
    df["Feature_Central_Plasticity"] = np.nan
    df.loc[is_acute, "Feature_Central_Plasticity"] = _safe_div(
        df.loc[is_acute, "MVb_hvr"], df.loc[is_acute, "MVb_baseline"]
    )
    df.loc[is_chronic, "Feature_Central_Plasticity"] = _safe_div(
        df.loc[is_chronic, "MVb_hypoxia_response"], df.loc[is_chronic, "MVb_baseline"]
    )

    # === 2. Ventilatory Strategy ===

    # Frekans oranı
    df["Feature_Frequency_Ratio"] = np.nan
    df.loc[is_acute, "Feature_Frequency_Ratio"] = _safe_div(
        df.loc[is_acute, "f_hvr"], df.loc[is_acute, "f_baseline"]
    )
    df.loc[is_chronic, "Feature_Frequency_Ratio"] = _safe_div(
        df.loc[is_chronic, "f_hypoxia_response"], df.loc[is_chronic, "f_baseline"]
    )

    # Tidal hacim oranı
    df["Feature_Volume_Ratio"] = np.nan
    df.loc[is_acute, "Feature_Volume_Ratio"] = _safe_div(
        df.loc[is_acute, "TVb_hvr"], df.loc[is_acute, "TVb_baseline"]
    )
    df.loc[is_chronic, "Feature_Volume_Ratio"] = _safe_div(
        df.loc[is_chronic, "TVb_hypoxia_response"], df.loc[is_chronic, "TVb_baseline"]
    )

    # Strateji önyargısı (frekans/hacim)
    df["Feature_Strategy_Bias"] = _safe_div(
        df["Feature_Frequency_Ratio"],
        df["Feature_Volume_Ratio"],
    )

    # === 3. Metabolic Coupling ===

    df["Feature_Metabolic_Cost"] = np.nan
    df.loc[is_acute, "Feature_Metabolic_Cost"] = _safe_div(
        df.loc[is_acute, "VCO2_hvr"], df.loc[is_acute, "VCO2_baseline"]
    )
    df.loc[is_chronic, "Feature_Metabolic_Cost"] = _safe_div(
        df.loc[is_chronic, "VCO2_hypoxia_response"], df.loc[is_chronic, "VCO2_baseline"]
    )

    df["Feature_Ventilation_Efficiency"] = np.nan
    df.loc[is_acute, "Feature_Ventilation_Efficiency"] = _safe_div(
        df.loc[is_acute, "MVb_hvr"], df.loc[is_acute, "VCO2_hvr"]
    )
    df.loc[is_chronic, "Feature_Ventilation_Efficiency"] = _safe_div(
        df.loc[is_chronic, "MVb_hypoxia_response"], df.loc[is_chronic, "VCO2_hypoxia_response"]
    )

    # === 4. Post-HVR / VAH Dynamics ===

    # Akut: post_HVR - baseline (hipoksi sonrası toparlanma)
    # Kronik: normoxia_response - baseline (VAH kanıtı — normokside ventilasyon yüksek kalıyor mu?)
    df["Feature_Post_Response"] = np.nan
    df.loc[is_acute, "Feature_Post_Response"] = (
        df.loc[is_acute, "MVb_post"] - df.loc[is_acute, "MVb_baseline"]
    )
    df.loc[is_chronic, "Feature_Post_Response"] = (
        df.loc[is_chronic, "MVb_normoxia_response"] - df.loc[is_chronic, "MVb_baseline"]
    )

    # Plastisite kalıcılığı
    # Akut: MVb_post / MVb_hvr
    # Kronik: MVb_normoxia_response / MVb_hypoxia_response
    df["Feature_Plasticity_Persistence"] = np.nan
    df.loc[is_acute, "Feature_Plasticity_Persistence"] = _safe_div(
        df.loc[is_acute, "MVb_post"], df.loc[is_acute, "MVb_hvr"]
    )
    df.loc[is_chronic, "Feature_Plasticity_Persistence"] = _safe_div(
        df.loc[is_chronic, "MVb_normoxia_response"], df.loc[is_chronic, "MVb_hypoxia_response"]
    )

    # === 5. VAH Evidence (Kronik gruplara özgü) ===
    # Normokside ventilasyonun baseline'a oranı — aklimatizasyon kanıtı
    df["Feature_VAH_Evidence"] = np.nan
    df.loc[is_chronic, "Feature_VAH_Evidence"] = _safe_div(
        df.loc[is_chronic, "MVb_normoxia_response"], df.loc[is_chronic, "MVb_baseline"]
    )

    # === 6. Missing value handling (group median) ===

    feature_cols = [c for c in df.columns if c.startswith("Feature_")]

    df[feature_cols] = (
        df.groupby("Group")[feature_cols]
        .transform(lambda x: x.fillna(x.median()))
    )

    return df


def summarize_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Compute group-level summary of engineered features.
    """

    feature_cols = [c for c in df.columns if c.startswith("Feature_")]

    summary = (
        df.groupby("Group")[feature_cols]
        .mean()
        .round(3)
        .reset_index()
    )

    return summary
