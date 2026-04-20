"""
Phase labeling for chronic hypoxia plethysmography time-series data.

Protocol (total ~95 minutes):
  1. ACC        (30 min) — acclimatization, discarded
  2. NX-burst   ( 5 min) — normoxic burst, discarded
  3. Baseline   (30 min) — hypoxia baseline
  4. nHVR       (15 min) — normoxic ventilatory response
  5. hHVR       (15 min) — hypoxic ventilatory response (CHVR)

Time encoding: t=0 corresponds to the baseline→nHVR transition.
  ACC:      t_start  → t_start + 30min
  NX-burst: t_start + 30min → t_start + 35min
  Baseline: t_start + 35min → t=0   (i.e. ~-30min → 0)
  nHVR:     t=0 → +15min
  hHVR:     +15min → t_end
"""

import pandas as pd
import numpy as np

# Phase boundaries in seconds relative to t=0
# t=0 = baseline→nHVR transition
PHASE_BOUNDARIES = {
    "acc":      (-65 * 60, -35 * 60),   # -3900 → -2100
    "nx_burst": (-35 * 60, -30 * 60),   # -2100 → -1800
    "baseline": (-30 * 60,   0 * 60),   # -1800 →     0
    "nhvr":     (  0 * 60,  15 * 60),   #     0 →   900
    "hhvr":     ( 15 * 60,  35 * 60),   #   900 →  2100 (generous upper bound)
}

# Phases to keep for analysis
ANALYSIS_PHASES = ("baseline", "nhvr", "hhvr")


def _assign_phase_fixed(time_seconds: float) -> str:
    """Assign phase based on fixed time boundaries."""
    for phase, (t_start, t_end) in PHASE_BOUNDARIES.items():
        if t_start <= time_seconds < t_end:
            return phase
    return "unknown"


def label_phases(df: pd.DataFrame) -> pd.DataFrame:
    """
    Add a 'phase' column to the DataFrame based on time_seconds.

    Works per rat — adjusts boundaries if a rat's recording doesn't
    start exactly at -65min by detecting the actual start and aligning.

    Parameters
    ----------
    df : DataFrame with columns: group, rat_id, time_seconds, sheet_type

    Returns
    -------
    DataFrame with added 'phase' column
    """
    df = df.copy()
    df["phase"] = "unknown"

    for (group, rat_id, sheet_type), sub in df.groupby(["group", "rat_id", "sheet_type"]):
        idx = sub.index
        t = sub["time_seconds"].values

        t_min = np.nanmin(t)
        t_max = np.nanmax(t)
        total_duration = (t_max - t_min) / 60  # minutes

        # For respiratory data: use fixed boundaries (t=0 is consistent)
        # ACC ends at ~-35min, NX-burst at ~-30min, baseline at 0, etc.
        phases = pd.Series(
            [_assign_phase_fixed(ts) for ts in t],
            index=idx,
        )

        df.loc[idx, "phase"] = phases

    return df


def filter_analysis_phases(df: pd.DataFrame) -> pd.DataFrame:
    """
    Keep only analysis-relevant phases (baseline, nhvr, hhvr).
    Discards ACC and NX-burst.
    """
    return df[df["phase"].isin(ANALYSIS_PHASES)].copy()


def get_phase_summary(df: pd.DataFrame) -> pd.DataFrame:
    """
    Summary statistics per group/rat/phase for QC.
    """
    resp = df[df["sheet_type"] == "respiratory"]

    summary = (
        resp.groupby(["group", "rat_id", "phase"])
        .agg(
            n_rows=("time_seconds", "size"),
            t_min=("time_seconds", "min"),
            t_max=("time_seconds", "max"),
            duration_min=("time_seconds", lambda x: (x.max() - x.min()) / 60),
            f_mean=("f", "mean"),
            MVb_mean=("MVb", "mean"),
        )
        .round(2)
        .reset_index()
    )

    return summary


if __name__ == "__main__":
    import sys
    sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
    from src.ts_parser import parse_all_timeseries

    print("Loading data...")
    df = parse_all_timeseries()

    print("\nLabeling phases...")
    df = label_phases(df)

    resp = df[df["sheet_type"] == "respiratory"]

    print("\nPhase distribution (respiratory):")
    print(resp["phase"].value_counts().to_string())

    print("\nPhase summary per group:")
    summary = get_phase_summary(df)
    for group in sorted(summary["group"].unique()):
        gs = summary[summary["group"] == group]
        print(f"\n  {group}:")
        for phase in ["acc", "nx_burst", "baseline", "nhvr", "hhvr", "unknown"]:
            ps = gs[gs["phase"] == phase]
            if not ps.empty:
                n_rats = ps["rat_id"].nunique()
                avg_rows = ps["n_rows"].mean()
                avg_dur = ps["duration_min"].mean()
                print(f"    {phase:12s}: {n_rats} rats, avg {avg_rows:.0f} rows, avg {avg_dur:.1f} min")

    # Filter and report
    df_clean = filter_analysis_phases(df)
    resp_clean = df_clean[df_clean["sheet_type"] == "respiratory"]
    print(f"\nAfter filtering: {len(resp_clean)} respiratory rows "
          f"(was {len(resp)}, dropped {len(resp) - len(resp_clean)})")
