"""Smoke tests for pipeline components."""
from pathlib import Path

import pandas as pd
import pytest

from src.clustering import (
    build_group_phenotype_table,
    find_optimal_k,
    fit_kmeans,
    get_clustering_features,
)
from src.dataset_builder import build_dataset, build_long_dataset
from src.feature_engineering import engineer_features
from src.mixed_models import run_glmm
from src.repeated_measures import run_repeated_measures_lmm
from src.statistics import run_anova, run_posthoc
from src.validation import run_all_validations


DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "processed_files"


@pytest.mark.skipif(not DATA_DIR.exists(), reason="data/processed_files not found")
def test_build_dataset_produces_valid_frame():
    df = build_dataset(DATA_DIR)
    assert len(df) > 0
    assert "Subject" in df.columns
    assert "Group" in df.columns
    required = ["f_baseline", "f_hvr", "MVb_baseline", "MVb_hvr", "VCO2_baseline", "VCO2_hvr"]
    for col in required:
        assert col in df.columns, f"Missing column: {col}"


@pytest.mark.skipif(not DATA_DIR.exists(), reason="data/processed_files not found")
def test_feature_engineering_produces_features():
    df = build_dataset(DATA_DIR)
    df_feat = engineer_features(df)
    feature_cols = [c for c in df_feat.columns if c.startswith("Feature_")]
    assert len(feature_cols) >= 9


@pytest.mark.skipif(not DATA_DIR.exists(), reason="data/processed_files not found")
def test_anova_runs_without_error():
    df = build_dataset(DATA_DIR)
    df_feat = engineer_features(df)
    results = run_anova(df_feat)
    assert len(results) > 0
    for feature, table in results.items():
        assert "F" in table.columns


@pytest.mark.skipif(not DATA_DIR.exists(), reason="data/processed_files not found")
def test_posthoc_tukey_runs_without_error():
    df = build_dataset(DATA_DIR)
    df_feat = engineer_features(df)
    results = run_posthoc(df_feat)
    for feature, table in results.items():
        assert isinstance(table, pd.DataFrame)
        assert len(table) > 0


@pytest.mark.skipif(not DATA_DIR.exists(), reason="data/processed_files not found")
def test_validation_completes():
    df = build_dataset(DATA_DIR)
    run_all_validations(df)


@pytest.mark.skipif(not DATA_DIR.exists(), reason="data/processed_files not found")
def test_clustering_runs():
    df = build_dataset(DATA_DIR)
    df_feat = engineer_features(df)
    X = get_clustering_features(df_feat)
    inertias, optimal_k = find_optimal_k(X)
    assert optimal_k >= 2
    assert len(inertias) >= 2
    df_out, _, _, cols = fit_kmeans(df_feat, n_clusters=optimal_k)
    assert "Phenotype" in df_out.columns
    assert len(cols) > 0
    count_table, density_table = build_group_phenotype_table(df_out)
    assert len(count_table) > 0
    assert "Toplam" in count_table.columns


@pytest.mark.skipif(not DATA_DIR.exists(), reason="data/processed_files not found")
def test_glmm_runs():
    df = build_dataset(DATA_DIR)
    df_feat = engineer_features(df)
    results = run_glmm(df_feat)
    assert len(results) > 0
    for feature, table in results.items():
        assert "Parameter" in table.columns
        assert "Coef" in table.columns


@pytest.mark.skipif(not DATA_DIR.exists(), reason="data/processed_files not found")
def test_repeated_measures_lmm_runs_with_expected_outputs():
    df = build_dataset(DATA_DIR)
    df_long = build_long_dataset(df)
    results = run_repeated_measures_lmm(df_long)

    assert len(results.fixed_effects) > 0
    assert not results.model_summary.empty
    assert not results.phase_contrasts.empty
    assert not results.interaction_contrasts.empty
    assert not results.missing_report.empty

    required = {
        "protocol",
        "parameter",
        "term",
        "coef",
        "p_value",
        "n_obs",
        "converged",
    }
    first_table = next(iter(results.fixed_effects.values()))
    assert required.issubset(first_table.columns)

    acute = results.interaction_contrasts[
        (results.interaction_contrasts["protocol"] == "Acute")
        & (results.interaction_contrasts["group"] == "DMSO")
        & (results.interaction_contrasts["reference_group"] == "CON")
    ]
    chronic = results.interaction_contrasts[
        (results.interaction_contrasts["protocol"] == "Chronic")
        & (results.interaction_contrasts["reference_group"] == "CSH_CON")
    ]
    assert not acute.empty
    assert not chronic.empty
    assert results.missing_report["has_missing"].any()
