import pandas as pd
import re


def normalize_columns(df):

    new_cols = []

    for c in df.columns:

        c = str(c).strip().lower()
        c = c.replace(" ", "_")

        if "baseline" in c:
            c = "baseline"
        elif c == "hx_burst":
            c = "burst"
        elif c == "nx_burst":
            c = "burst"
        elif c == "post_hvr":
            c = "post"
        elif c == "pre_hhvr":
            c = "normoxia_response"
        elif c == "nhvr":
            c = "normoxia_response"
        elif c == "hhvr":
            c = "hypoxia_response"
        elif c == "hvr":
            c = "hvr"

        new_cols.append(c)

    df.columns = new_cols

    return df


def get_val(row, col):
    """Extract single numeric value. Handles duplicate columns (e.g. multiple HVR trials)."""
    if col not in row.index:
        return None

    val = row[col]

    # Multiple HVR columns: pandas returns Series. Use mean of numeric values.
    if isinstance(val, pd.Series):
        numeric = pd.to_numeric(val, errors="coerce").dropna()
        if numeric.empty:
            return None
        return float(numeric.mean())

    # Single value: ensure numeric
    parsed = pd.to_numeric(val, errors="coerce")
    return None if pd.isna(parsed) else float(parsed)


def extract_block(df, block_name):

    block_row = None

    for i in range(len(df)):
        if str(df.iloc[i,0]).strip().lower() == block_name.lower():
            block_row = i
            break

    if block_row is None:
        return None

    header = df.iloc[block_row + 1]

    data = df.iloc[block_row + 2:block_row + 14].copy()

    data.columns = header
    data = data.reset_index(drop=True)

    data = normalize_columns(data)

    return data


def parse_excel_file(file_path):

    df = pd.read_excel(file_path, header=None, engine="openpyxl")

    filename = file_path.name

    group_match = re.search(r"\d+_\d+_(.*?)_(?:fR_Vt|V_VCO2)", filename)
    group = group_match.group(1) if group_match else "UNKNOWN"

    protocol = "Chronic" if "CSH" in group else "Acute"

    rows = []

    # -------- fR_Vt files --------

    if "fR_Vt" in filename:

        f_block = extract_block(df, "f")
        tvb_block = extract_block(df, "TVb")

        if f_block is None or tvb_block is None:
            return None

        for i in range(12):

            subject = str(f_block.iloc[i, 0])

            row_f = f_block.iloc[i]
            row_t = tvb_block.iloc[i]

            row_dict = {
                "Subject": subject,
                "Group": group,
                "Protocol": protocol,

                "f_burst": get_val(row_f, "burst"),
                "f_baseline": get_val(row_f, "baseline"),

                "TVb_burst": get_val(row_t, "burst"),
                "TVb_baseline": get_val(row_t, "baseline"),
            }

            if protocol == "Acute":
                row_dict["f_hvr"] = get_val(row_f, "hvr")
                row_dict["f_post"] = get_val(row_f, "post")
                row_dict["f_normoxia_response"] = None
                row_dict["f_hypoxia_response"] = None

                row_dict["TVb_hvr"] = get_val(row_t, "hvr")
                row_dict["TVb_post"] = get_val(row_t, "post")
                row_dict["TVb_normoxia_response"] = None
                row_dict["TVb_hypoxia_response"] = None
            else:
                row_dict["f_hvr"] = None
                row_dict["f_post"] = None
                row_dict["f_normoxia_response"] = get_val(row_f, "normoxia_response")
                row_dict["f_hypoxia_response"] = get_val(row_f, "hypoxia_response")

                row_dict["TVb_hvr"] = None
                row_dict["TVb_post"] = None
                row_dict["TVb_normoxia_response"] = get_val(row_t, "normoxia_response")
                row_dict["TVb_hypoxia_response"] = get_val(row_t, "hypoxia_response")

            rows.append(row_dict)

    # -------- V_VCO2 files --------

    if "V_VCO2" in filename:

        mvb_block = extract_block(df, "MVb")
        vco2_block = extract_block(df, "VCO2")

        if mvb_block is None or vco2_block is None:
            return None

        for i in range(12):

            subject = str(mvb_block.iloc[i, 0])

            row_m = mvb_block.iloc[i]
            row_v = vco2_block.iloc[i]

            row_dict = {
                "Subject": subject,
                "Group": group,
                "Protocol": protocol,

                "MVb_burst": get_val(row_m, "burst"),
                "MVb_baseline": get_val(row_m, "baseline"),

                "VCO2_burst": get_val(row_v, "burst"),
                "VCO2_baseline": get_val(row_v, "baseline"),
            }

            if protocol == "Acute":
                row_dict["MVb_hvr"] = get_val(row_m, "hvr")
                row_dict["MVb_post"] = get_val(row_m, "post")
                row_dict["MVb_normoxia_response"] = None
                row_dict["MVb_hypoxia_response"] = None

                row_dict["VCO2_hvr"] = get_val(row_v, "hvr")
                row_dict["VCO2_post"] = get_val(row_v, "post")
                row_dict["VCO2_normoxia_response"] = None
                row_dict["VCO2_hypoxia_response"] = None
            else:
                row_dict["MVb_hvr"] = None
                row_dict["MVb_post"] = None
                row_dict["MVb_normoxia_response"] = get_val(row_m, "normoxia_response")
                row_dict["MVb_hypoxia_response"] = get_val(row_m, "hypoxia_response")

                row_dict["VCO2_hvr"] = None
                row_dict["VCO2_post"] = None
                row_dict["VCO2_normoxia_response"] = get_val(row_v, "normoxia_response")
                row_dict["VCO2_hypoxia_response"] = get_val(row_v, "hypoxia_response")

            rows.append(row_dict)

    return pd.DataFrame(rows)