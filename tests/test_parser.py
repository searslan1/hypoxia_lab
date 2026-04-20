"""Unit tests for src.parser."""
import pandas as pd
import pytest

from src.parser import get_val, normalize_columns


class TestGetVal:
    """Tests for get_val with single values and multiple HVR columns (Series)."""

    def test_single_numeric(self):
        row = pd.Series({"baseline": 100.0, "hvr": 150.0, "post_hvr": 120.0})
        assert get_val(row, "hvr") == 150.0
        assert get_val(row, "baseline") == 100.0

    def test_multiple_hvr_columns_returns_mean(self):
        row = pd.Series({"hvr": pd.Series([155.43, 131.74])})
        result = get_val(row, "hvr")
        assert result is not None
        assert abs(result - 143.585) < 0.01

    def test_missing_column_returns_none(self):
        row = pd.Series({"baseline": 100.0})
        assert get_val(row, "hvr") is None

    def test_non_numeric_returns_none(self):
        row = pd.Series({"hvr": "invalid"})
        assert get_val(row, "hvr") is None

    def test_series_with_nan_drops_and_averages(self):
        row = pd.Series({"hvr": pd.Series([10.0, float("nan"), 20.0])})
        result = get_val(row, "hvr")
        assert result == 15.0


class TestNormalizeColumns:
    """Tests for normalize_columns."""

    def test_acute_columns_normalized(self):
        df = pd.DataFrame(columns=["Baseline", "HVR", "post_HVR"])
        result = normalize_columns(df)
        assert list(result.columns) == ["baseline", "hvr", "post"]

    def test_chronic_columns_normalized(self):
        df = pd.DataFrame(columns=["Baseline", "pre_hHVR", "hHVR"])
        result = normalize_columns(df)
        assert list(result.columns) == ["baseline", "normoxia_response", "hypoxia_response"]

    def test_chronic_nhvr_columns_normalized(self):
        df = pd.DataFrame(columns=["Baseline", "nHVR", "hHVR"])
        result = normalize_columns(df)
        assert list(result.columns) == ["baseline", "normoxia_response", "hypoxia_response"]

    def test_burst_columns_normalized(self):
        df = pd.DataFrame(columns=["HX_Burst", "Baseline"])
        result = normalize_columns(df)
        assert list(result.columns) == ["burst", "baseline"]

        df2 = pd.DataFrame(columns=["NX_Burst", "Baseline"])
        result2 = normalize_columns(df2)
        assert list(result2.columns) == ["burst", "baseline"]
