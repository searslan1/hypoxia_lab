"""
K-Means kümeleme: MVb Yanıt, Santral Plastisite, Solunum Stratejisi vb. özniteliklere göre fenotip belirleme.
"""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler


CLUSTERING_FEATURES = [
    "Feature_MVb_Response",
    "Feature_Central_Plasticity",
    "Feature_Strategy_Bias",
    "Feature_Frequency_Ratio",
    "Feature_Volume_Ratio",
]


def get_clustering_features(df: pd.DataFrame, feature_cols: list | None = None) -> pd.DataFrame:
    """Seçilen özniteliklerin subset'ini döner. NaN satırları çıkarır."""
    cols = feature_cols or CLUSTERING_FEATURES
    available = [c for c in cols if c in df.columns]
    if not available:
        raise ValueError("Kümeleme için gerekli öznitelikler bulunamadı.")
    X = df[available].copy()
    X = X.apply(pd.to_numeric, errors="coerce")
    return X.dropna(how="any")


def find_optimal_k(
    X: pd.DataFrame | np.ndarray,
    k_range: tuple[int, int] = (2, 10),
) -> tuple[dict[int, float], int]:
    """
    Elbow metodu ile inertia değerlerini hesaplar.
    Returns: (inertias dict, suggested k)
    """
    if hasattr(X, "values"):
        X = X.values
    X = np.asarray(X, dtype=float)
    X = StandardScaler().fit_transform(X)

    inertias = {}
    for k in range(k_range[0], k_range[1] + 1):
        km = KMeans(n_clusters=k, random_state=42, n_init=10)
        km.fit(X)
        inertias[k] = km.inertia_

    suggested = _suggest_elbow(list(inertias.keys()), list(inertias.values()))
    return inertias, suggested


def _suggest_elbow(ks: list, inertias: list) -> int:
    """Dirsek noktasını bul: eğriliğin en yüksek olduğu k."""
    if len(ks) < 3:
        return ks[-1] if ks else 3
    deltas = np.diff(inertias)
    if len(deltas) < 2:
        return ks[len(deltas)]
    second_deriv = np.diff(deltas)
    elbow_idx = np.argmax(np.abs(second_deriv))
    return ks[min(elbow_idx + 1, len(ks) - 1)]


def fit_kmeans(
    df: pd.DataFrame,
    n_clusters: int,
    feature_cols: list | None = None,
) -> pd.DataFrame:
    """
    StandardScaler + KMeans ile kümeleme. Her denek için Phenotype sütunu eklenir.
    """
    cols = feature_cols or CLUSTERING_FEATURES
    available = [c for c in cols if c in df.columns]
    if not available:
        raise ValueError("Kümeleme için gerekli öznitelikler bulunamadı.")

    X = df[available].copy()
    X = X.apply(pd.to_numeric, errors="coerce")
    valid_mask = X.notna().all(axis=1)
    valid_idx = X.index[valid_mask].tolist()
    X_clean = X.loc[valid_idx].values

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X_clean)

    km = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    labels = km.fit_predict(X_scaled)

    df_out = df.copy()
    df_out["Phenotype"] = np.nan
    df_out.loc[valid_idx, "Phenotype"] = labels
    df_out["Phenotype"] = df_out["Phenotype"].astype("Int64")

    return df_out, scaler, km, available


def build_group_phenotype_table(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Grup x Fenotip yoğunluk tabloları.
    Returns: (count_table, density_table with proportions)
    """
    if "Phenotype" not in df.columns:
        raise ValueError("DataFrame'de 'Phenotype' sütunu bulunamadı.")

    valid = df.dropna(subset=["Phenotype"])
    valid = valid[valid["Phenotype"].notna()].copy()
    valid["Phenotype"] = valid["Phenotype"].astype(int)

    count_table = (
        valid.groupby(["Group", "Phenotype"])
        .size()
        .unstack(fill_value=0)
    )
    count_table.columns = [f"Phenotype_{c}" for c in count_table.columns]
    count_table["Toplam"] = count_table.sum(axis=1)

    group_totals = count_table["Toplam"]
    density_table = count_table.drop(columns="Toplam").div(group_totals, axis=0) * 100
    density_table["Toplam"] = 100.0

    return count_table, density_table
