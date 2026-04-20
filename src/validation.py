import pandas as pd
import numpy as np


EXPECTED_COLUMNS = [
    "Subject", "Group", "Protocol",

    "f_burst", "f_baseline",
    "TVb_burst", "TVb_baseline",

    "MVb_burst", "MVb_baseline",

    "VCO2_burst", "VCO2_baseline",
]


def validate_structure(df: pd.DataFrame):

    missing = [c for c in EXPECTED_COLUMNS if c not in df.columns]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    print("Structure check: OK")


def validate_group_sizes(df: pd.DataFrame):

    counts = df.groupby("Group").size()

    print("\nRat count per group:")
    print(counts)

    if (counts != 12).any():
        print("WARNING: Some groups do not contain 12 rats")


def validate_numeric_ranges(df: pd.DataFrame):

    numeric_cols = df.select_dtypes(include=np.number).columns

    negatives = (df[numeric_cols] < 0).sum()

    if negatives.sum() > 0:
        print("\nNegative values detected:")
        print(negatives[negatives > 0])


def validate_mvb_consistency(df: pd.DataFrame):

    df = df.copy()

    df["MVb_calc_baseline"] = df["f_baseline"] * df["TVb_baseline"]

    df["MVb_error_baseline"] = (
        df["MVb_baseline"] - df["MVb_calc_baseline"]
    ).abs()

    print("\nMean MVb error (baseline):",
          df["MVb_error_baseline"].mean())

    # Akut: f_hvr * TVb_hvr vs MVb_hvr
    acute = df[df["Protocol"] == "Acute"].copy()
    if not acute.empty and "f_hvr" in acute.columns:
        acute["MVb_calc_hvr"] = acute["f_hvr"] * acute["TVb_hvr"]
        acute["MVb_error_hvr"] = (acute["MVb_hvr"] - acute["MVb_calc_hvr"]).abs()
        print("Mean MVb error (Acute HVR):", acute["MVb_error_hvr"].mean())

    # Kronik: f_hypoxia_response * TVb_hypoxia_response vs MVb_hypoxia_response
    chronic = df[df["Protocol"] == "Chronic"].copy()
    if not chronic.empty and "f_hypoxia_response" in chronic.columns:
        chronic["MVb_calc_hyp"] = chronic["f_hypoxia_response"] * chronic["TVb_hypoxia_response"]
        chronic["MVb_error_hyp"] = (chronic["MVb_hypoxia_response"] - chronic["MVb_calc_hyp"]).abs()
        print("Mean MVb error (Chronic hypoxia_response):", chronic["MVb_error_hyp"].mean())


def run_all_validations(df: pd.DataFrame):

    validate_structure(df)

    validate_group_sizes(df)

    validate_numeric_ranges(df)

    validate_mvb_consistency(df)