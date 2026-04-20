"""
Preprocessing and quality control for chronic hypoxia time-series data.

Steps:
  1. Outlier removal (physiological range filtering)
  2. Missing value interpolation (short gaps only)
  3. Uniform 2-second resampling
  4. Per-rat baseline normalization
  5. QC report generation
"""

import pandas as pd
import numpy as np


# Physiological plausible ranges for rat plethysmography
PHYSIOLOGICAL_RANGES = {
    "f":    (20, 500),       # breaths/min
    "TVb":  (0.1, 50),       # mL
    "MVb":  (5, 2000),       # mL/min
    "Penh": (0, 10),         # dimensionless
    "Ti":   (0.02, 3.0),     # seconds
    "Te":   (0.02, 3.0),     # seconds
}

# Columns used as LSTM input channels
ANALYSIS_CHANNELS = ["f", "TVb", "MVb", "Penh", "Ti", "Te", "EF50", "PIFb", "PEFb"]

# Resampling interval
RESAMPLE_INTERVAL_S = 2.0


def remove_outliers(df: pd.DataFrame) -> pd.DataFrame:
    """
    Replace values outside physiological ranges with NaN.
    Only applies to columns defined in PHYSIOLOGICAL_RANGES.
    """
    df = df.copy()
    for col, (lo, hi) in PHYSIOLOGICAL_RANGES.items():
        if col in df.columns:
            mask = (df[col] < lo) | (df[col] > hi)
            n_outliers = mask.sum()
            if n_outliers > 0:
                df.loc[mask, col] = np.nan
    return df


def interpolate_gaps(df: pd.DataFrame, max_gap: int = 5) -> pd.DataFrame:
    """
    Linear interpolation for short gaps (up to max_gap consecutive NaNs).
    Applied per rat, per phase, on numeric columns.
    """
    df = df.copy()
    numeric_cols = [c for c in ANALYSIS_CHANNELS if c in df.columns]

    for (group, rat_id, phase), sub in df.groupby(["group", "rat_id", "phase"]):
        idx = sub.index
        for col in numeric_cols:
            series = sub[col].copy()
            # Only interpolate gaps <= max_gap
            interpolated = series.interpolate(method="linear", limit=max_gap)
            df.loc[idx, col] = interpolated

    return df


def resample_uniform(df: pd.DataFrame, interval_s: float = RESAMPLE_INTERVAL_S) -> pd.DataFrame:
    """
    Resample each rat's data to uniform time intervals within each phase.
    Uses linear interpolation on the time axis.
    """
    resampled = []

    for (group, rat_id, sheet_type, phase), sub in df.groupby(
        ["group", "rat_id", "sheet_type", "phase"]
    ):
        if sheet_type != "respiratory":
            resampled.append(sub)
            continue

        sub = sub.sort_values("time_seconds").copy()
        t_min = sub["time_seconds"].min()
        t_max = sub["time_seconds"].max()

        new_times = np.arange(t_min, t_max, interval_s)
        if len(new_times) == 0:
            continue

        new_df = pd.DataFrame({"time_seconds": new_times})
        new_df["group"] = group
        new_df["rat_id"] = rat_id
        new_df["sheet_type"] = sheet_type
        new_df["phase"] = phase

        # Interpolate each channel
        numeric_cols = [c for c in ANALYSIS_CHANNELS if c in sub.columns]
        for col in numeric_cols:
            valid = sub.dropna(subset=[col])
            if len(valid) < 2:
                new_df[col] = np.nan
            else:
                new_df[col] = np.interp(new_times, valid["time_seconds"].values, valid[col].values)

        resampled.append(new_df)

    return pd.concat(resampled, ignore_index=True)


def normalize_to_baseline(df: pd.DataFrame) -> pd.DataFrame:
    """
    Normalize each channel by dividing by the rat's baseline phase mean.
    This makes values relative: 1.0 = baseline level.
    """
    df = df.copy()
    numeric_cols = [c for c in ANALYSIS_CHANNELS if c in df.columns]

    for (group, rat_id), sub in df.groupby(["group", "rat_id"]):
        baseline = sub[sub["phase"] == "baseline"]
        if baseline.empty:
            continue

        for col in numeric_cols:
            bl_mean = baseline[col].mean()
            if bl_mean != 0 and not np.isnan(bl_mean):
                idx = sub.index
                df.loc[idx, f"{col}_norm"] = df.loc[idx, col] / bl_mean

    return df


def generate_qc_report(df: pd.DataFrame) -> pd.DataFrame:
    """
    Generate a QC report per rat: completeness, NaN ratios, duration per phase.
    """
    resp = df[(df["sheet_type"] == "respiratory")].copy()
    reports = []

    for (group, rat_id), sub in resp.groupby(["group", "rat_id"]):
        row = {"group": group, "rat_id": rat_id}

        for phase in ["baseline", "nhvr", "hhvr"]:
            psub = sub[sub["phase"] == phase]
            row[f"{phase}_n"] = len(psub)
            row[f"{phase}_dur_min"] = (
                (psub["time_seconds"].max() - psub["time_seconds"].min()) / 60
                if len(psub) > 1 else 0
            )

            # NaN ratio for key channels
            for col in ["f", "MVb", "TVb"]:
                if col in psub.columns and len(psub) > 0:
                    row[f"{phase}_{col}_nan_pct"] = psub[col].isna().mean() * 100
                else:
                    row[f"{phase}_{col}_nan_pct"] = 100.0

        # Overall quality flag
        total = sum(row.get(f"{p}_n", 0) for p in ["baseline", "nhvr", "hhvr"])
        nan_avg = np.mean([
            row.get(f"{p}_{c}_nan_pct", 100)
            for p in ["baseline", "nhvr", "hhvr"]
            for c in ["f", "MVb", "TVb"]
        ])
        row["total_rows"] = total
        row["avg_nan_pct"] = round(nan_avg, 2)
        row["quality"] = "good" if nan_avg < 5 and total > 1000 else (
            "usable" if nan_avg < 20 and total > 500 else "poor"
        )

        reports.append(row)

    return pd.DataFrame(reports)


def run_preprocessing(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Full preprocessing pipeline:
      1. Filter to analysis phases (baseline, nhvr, hhvr)
      2. Remove outliers
      3. Interpolate short gaps
      4. Resample to uniform 2s intervals
      5. Normalize to baseline
      6. Generate QC report

    Returns (preprocessed_df, qc_report)
    """
    from src.ts_phases import filter_analysis_phases

    print("  [1/5] Filtering analysis phases...")
    df = filter_analysis_phases(df)

    print("  [2/5] Removing outliers...")
    df = remove_outliers(df)

    print("  [3/5] Interpolating gaps...")
    df = interpolate_gaps(df)

    print("  [4/5] Resampling to uniform 2s intervals...")
    df = resample_uniform(df)

    print("  [5/5] Normalizing to baseline...")
    df = normalize_to_baseline(df)

    qc = generate_qc_report(df)

    return df, qc


if __name__ == "__main__":
    import sys
    sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))

    from src.ts_parser import parse_all_timeseries
    from src.ts_phases import label_phases

    print("Loading data...")
    df = parse_all_timeseries()

    print("Labeling phases...")
    df = label_phases(df)

    print("Running preprocessing...")
    df_clean, qc = run_preprocessing(df)

    print(f"\nPreprocessed: {len(df_clean)} rows")
    print(f"Columns: {list(df_clean.columns)}")
    print(f"\nPhase distribution:")
    resp = df_clean[df_clean["sheet_type"] == "respiratory"]
    print(resp["phase"].value_counts().to_string())

    print(f"\nQC Report:")
    print(qc[["group", "rat_id", "total_rows", "avg_nan_pct", "quality"]].to_string(index=False))

    good = (qc["quality"] == "good").sum()
    usable = (qc["quality"] == "usable").sum()
    poor = (qc["quality"] == "poor").sum()
    print(f"\nSummary: {good} good, {usable} usable, {poor} poor (of {len(qc)} rats)")

    # Save outputs
    from pathlib import Path
    out_dir = Path("outputs/timeseries")
    out_dir.mkdir(parents=True, exist_ok=True)
    df_clean.to_parquet(out_dir / "ts_dataset.parquet", index=False)
    qc.to_csv(out_dir / "qc_report.csv", index=False)
    print(f"\nSaved to {out_dir}/")
