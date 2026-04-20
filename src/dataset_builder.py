from pathlib import Path
import pandas as pd
from src.parser import parse_excel_file


MECHANISM_MAP = {
    "CON": "Control",
    "DMSO": "Control",
    "CSH_CON": "Control",
    "CSH_DMSO": "Control",
    "CSH_KET": "Plasticity",
    "CSH_SB": "Plasticity",
    "CSH_IST": "Plasticity",
    "CSH_IBU": "Inflammation",
}


def build_dataset(data_dir):

    data_dir = Path(data_dir)

    tables = []

    for file in data_dir.glob("*.xlsx"):

        parsed = parse_excel_file(file)

        if parsed is not None:
            tables.append(parsed)

    if len(tables) == 0:
        raise ValueError("No valid tables parsed.")

    df = pd.concat(tables)

    df = df.groupby(["Subject", "Group"]).first().reset_index()

    df["Mechanism_Axis"] = df["Group"].map(MECHANISM_MAP).fillna("Unknown")

    return df


# ---------------------------------------------------------------------------
# Long-format: repeated measures analizi için
# ---------------------------------------------------------------------------

PARAMS = ["f", "TVb", "MVb", "VCO2"]


def build_long_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """
    Wide-format dataset'i long-format'a dönüştürür.

    Akut gruplar:   baseline / hvr / post  (3 faz)
    Kronik gruplar: baseline / normoxia_response / hypoxia_response  (3 faz)

    Çıktı sütunları: Subject | Group | Protocol | Mechanism_Axis | Parameter | Phase | Value
    """
    long_rows = []

    for _, row in df.iterrows():
        base = {
            "Subject": row["Subject"],
            "Group": row["Group"],
            "Protocol": row["Protocol"],
            "Mechanism_Axis": row["Mechanism_Axis"],
        }

        for param in PARAMS:
            # baseline her iki protokol için var
            bl_val = row.get(f"{param}_baseline")
            if pd.notna(bl_val):
                long_rows.append({**base, "Parameter": param, "Phase": "baseline", "Value": bl_val})

            if row["Protocol"] == "Acute":
                phases = [("hvr", "hvr"), ("post", "post")]
            else:
                phases = [("normoxia_response", "normoxia_response"), ("hypoxia_response", "hypoxia_response")]

            for col_suffix, phase_name in phases:
                val = row.get(f"{param}_{col_suffix}")
                if pd.notna(val):
                    long_rows.append({**base, "Parameter": param, "Phase": phase_name, "Value": val})

    return pd.DataFrame(long_rows)
