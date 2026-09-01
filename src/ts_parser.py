"""
Time-series parser for chronic hypoxia plethysmography data.

Reads breath-by-breath respiratory and metabolic data from Excel files
in data/raw-data2/. Each file contains 12 rats (24 sheets: 12 respiratory + 12 metabolic).

Sheet naming varies across files — parser auto-detects header rows and
classifies sheets as respiratory vs metabolic.
"""

import re
from pathlib import Path

import numpy as np
import pandas as pd


# Respiratory columns expected in breath-by-breath sheets
RESP_COLS = [
    "Time", "f", "TVb", "MVb", "Penh", "PAU", "Rpef", "Comp",
    "PIFb", "PEFb", "Ti", "Te", "EF50", "EIP", "EEP",
    "Tr", "Tbody", "Tc", "RH", "Rinx",
]

# Metabolic columns expected in MET sheets
MET_COLS = ["Time", "O2ref", "O2out", "CO2ref", "CO2out", "Flow", "MR", "VO2", "VCO2", "RQ"]

# Group name extracted from filename pattern: "CSH_XXX TUM DATALAR.xlsx"
_GROUP_RE = re.compile(r"^(CSH_\w+)\s+TUM", re.IGNORECASE)

# Rat ID extraction from sheet name
_RAT_RE = re.compile(r"(?:rat|r)(\d+)", re.IGNORECASE)


def _extract_group(filename: str) -> str:
    m = _GROUP_RE.match(filename)
    if m:
        return m.group(1).upper()
    raise ValueError(f"Cannot extract group from filename: {filename}")


def _extract_rat_id(sheet_name: str) -> int:
    m = _RAT_RE.search(sheet_name)
    if m:
        return int(m.group(1))
    raise ValueError(f"Cannot extract rat ID from sheet: {sheet_name}")


def _is_met_sheet(sheet_name: str) -> bool:
    s = sheet_name.lower().replace(" ", "")
    return "met" in s or bool(re.match(r"^r\d+m$", s))


def _find_header_row(df_raw: pd.DataFrame, marker: str = "Time") -> int:
    for i in range(min(10, len(df_raw))):
        row_vals = [str(v).strip() for v in df_raw.iloc[i].values]
        if marker in row_vals:
            return i
    raise ValueError(f"Header row with '{marker}' not found in first 10 rows")


def _time_to_seconds(t) -> float:
    try:
        t = str(t).strip()
        neg = t.startswith("-")
        t = t.lstrip("-")
        parts = t.split(":")
        h, m = int(parts[0]), int(parts[1])
        s = float(parts[2])
        total = h * 3600 + m * 60 + s
        return -total if neg else total
    except Exception:
        return np.nan


def _truncate_at_time_break(df: pd.DataFrame, sheet_name: str) -> pd.DataFrame:
    """
    Cut a sheet at the first backward jump in time.

    A sheet holds one continuous recording, so time must increase throughout.
    A backward jump means a second block was pasted below the first — in
    CSH_CON_R1 the metabolic table sits under the respiratory one, and its
    columns line up under the respiratory headers (CO2ref lands in MVb).
    Without this cut the rows parse silently and look like real breaths.
    """
    valid = df["time_seconds"].dropna()
    if len(valid) < 2:
        return df

    backward = valid.index[valid.diff().lt(0).fillna(False)]
    if len(backward) == 0:
        return df

    # Cut after the last good row, so the blank rows and pasted header that sit
    # between the two blocks go with the block they belong to.
    first_bad = valid.index.get_loc(backward[0])
    cut = df.index.get_loc(valid.index[first_bad - 1]) + 1
    print(f"  WARN: {sheet_name}: time jumps backward at row {cut}; "
          f"dropping {len(df) - cut} trailing rows")
    return df.iloc[:cut]


def _read_sheet(filepath: str, sheet_name: str) -> pd.DataFrame:
    """Read a single sheet, auto-detecting header row."""
    df_raw = pd.read_excel(filepath, sheet_name=sheet_name, header=None, engine="openpyxl")

    # Try to find header with "Time"; if not found try "O2ref" (some MET sheets lack Time)
    try:
        hdr = _find_header_row(df_raw, "Time")
    except ValueError:
        try:
            hdr = _find_header_row(df_raw, "O2ref")
        except ValueError:
            return pd.DataFrame()

    df = pd.read_excel(filepath, sheet_name=sheet_name, header=hdr, engine="openpyxl")
    df = df.drop(columns=[c for c in df.columns if "Unnamed" in str(c)], errors="ignore")

    # Convert Time to seconds if present
    if "Time" in df.columns:
        df["time_seconds"] = df["Time"].apply(_time_to_seconds)
        df = _truncate_at_time_break(df, sheet_name)
    else:
        df["time_seconds"] = np.nan

    return df


def _classify_sheets(sheet_names: list[str]) -> tuple[list[str], list[str]]:
    """Split sheet list into respiratory and metabolic sheets, ordered by rat ID."""
    resp, met = [], []
    for s in sheet_names:
        if _is_met_sheet(s):
            met.append(s)
        else:
            resp.append(s)

    resp.sort(key=lambda s: _extract_rat_id(s))
    met.sort(key=lambda s: _extract_rat_id(s))
    return resp, met


def parse_timeseries_file(filepath: str | Path) -> pd.DataFrame:
    """
    Parse a single group Excel file into a long-format DataFrame.

    Returns DataFrame with columns:
        group, rat_id, time_seconds, sheet_type, f, TVb, MVb, ...
    """
    filepath = Path(filepath)
    group = _extract_group(filepath.name)

    wb = pd.ExcelFile(filepath, engine="openpyxl")
    resp_sheets, met_sheets = _classify_sheets(wb.sheet_names)

    all_rows = []

    # Parse respiratory sheets
    for sheet in resp_sheets:
        rat_id = _extract_rat_id(sheet)
        df = _read_sheet(str(filepath), sheet)
        if df.empty:
            print(f"  WARN: empty sheet {sheet} in {filepath.name}")
            continue

        df["group"] = group
        df["rat_id"] = rat_id
        df["sheet_type"] = "respiratory"
        all_rows.append(df)

    # Parse metabolic sheets
    for sheet in met_sheets:
        rat_id = _extract_rat_id(sheet)
        df = _read_sheet(str(filepath), sheet)
        if df.empty:
            print(f"  WARN: empty sheet {sheet} in {filepath.name}")
            continue

        df["group"] = group
        df["rat_id"] = rat_id
        df["sheet_type"] = "metabolic"
        all_rows.append(df)

    wb.close()

    if not all_rows:
        return pd.DataFrame()

    result = pd.concat(all_rows, ignore_index=True)

    # Drop rows where time is NaN
    result = result.dropna(subset=["time_seconds"])

    # Convert numeric columns
    numeric_cols = [c for c in result.columns if c not in ("Time", "group", "sheet_type")]
    for col in numeric_cols:
        result[col] = pd.to_numeric(result[col], errors="coerce")

    return result


def parse_all_timeseries(data_dir: str | Path = "data/raw-data2") -> pd.DataFrame:
    """
    Parse all group Excel files in data_dir.

    Returns combined long-format DataFrame with all groups and rats.
    """
    data_dir = Path(data_dir)
    files = sorted(data_dir.glob("*.xlsx"))

    all_groups = []
    for f in files:
        print(f"Parsing {f.name}...")
        df = parse_timeseries_file(f)
        if not df.empty:
            n_rats = df["rat_id"].nunique()
            n_resp = len(df[df["sheet_type"] == "respiratory"])
            print(f"  -> {n_rats} rats, {n_resp} respiratory rows")
            all_groups.append(df)

    if not all_groups:
        raise FileNotFoundError(f"No valid Excel files found in {data_dir}")

    combined = pd.concat(all_groups, ignore_index=True)
    print(f"\nTotal: {combined['group'].nunique()} groups, "
          f"{combined.groupby('group')['rat_id'].nunique().sum()} rats, "
          f"{len(combined)} rows")

    return combined


if __name__ == "__main__":
    df = parse_all_timeseries()
    print("\nColumns:", list(df.columns))
    print("Shape:", df.shape)
    print("\nGroups:")
    for g, gdf in df.groupby("group"):
        n = gdf["rat_id"].nunique()
        resp = len(gdf[gdf["sheet_type"] == "respiratory"])
        met = len(gdf[gdf["sheet_type"] == "metabolic"])
        print(f"  {g}: {n} rats, {resp} resp rows, {met} met rows")
