"""Unit tests for src.ts_parser."""
import numpy as np
import pandas as pd

from src.ts_parser import (
    _extract_group,
    _extract_rat_id,
    _is_met_sheet,
    _time_to_seconds,
    _truncate_at_time_break,
)


class TestTimeToSeconds:
    """Negative baseline times arrive as text, post-onset times as datetime.time."""

    def test_negative_text_time(self):
        assert _time_to_seconds("-01:04:57.5") == -3897.5

    def test_positive_text_time(self):
        assert _time_to_seconds("00:30:38") == 1838.0

    def test_datetime_time_object(self):
        import datetime

        assert _time_to_seconds(datetime.time(0, 30, 38)) == 1838.0

    def test_zero(self):
        assert _time_to_seconds("00:00:00") == 0.0

    def test_unparseable_returns_nan(self):
        assert np.isnan(_time_to_seconds("O2ref"))
        assert np.isnan(_time_to_seconds(None))


class TestTruncateAtTimeBreak:
    """A sheet is one recording, so time must never go backward."""

    def _frame(self, seconds):
        return pd.DataFrame({"time_seconds": seconds, "MVb": range(len(seconds))})

    def test_monotonic_sheet_untouched(self):
        df = self._frame([-100.0, -50.0, 0.0, 50.0])
        assert len(_truncate_at_time_break(df, "R2")) == 4

    def test_pasted_second_block_dropped(self):
        # CSH_CON_R1 shape: recording ends, then a metabolic table restarts at -3851s
        df = self._frame([-100.0, -50.0, 0.0, 1838.0, -3851.0, -3701.0])
        out = _truncate_at_time_break(df, "CSH_CON_R1")
        assert len(out) == 4
        assert out["time_seconds"].max() == 1838.0

    def test_nan_rows_between_blocks_are_spanned(self):
        df = self._frame([-100.0, 0.0, 1838.0, np.nan, np.nan, -3851.0])
        assert len(_truncate_at_time_break(df, "CSH_CON_R1")) == 3

    def test_too_short_to_judge(self):
        df = self._frame([0.0])
        assert len(_truncate_at_time_break(df, "R2")) == 1


class TestSheetNaming:
    """Sheet names are inconsistent across the six group files."""

    def test_group_from_filename(self):
        assert _extract_group("CSH_IBU TUM DATALAR.xlsx") == "CSH_IBU"

    def test_rat_id_across_naming_styles(self):
        assert _extract_rat_id("CSH_CON_R1") == 1
        assert _extract_rat_id("csh dmso r1") == 1
        assert _extract_rat_id("CSH_IST_RAT12") == 12
        assert _extract_rat_id("R10 MET") == 10

    def test_met_sheet_detection(self):
        assert _is_met_sheet("R2 MET")
        assert _is_met_sheet("R1M")
        assert _is_met_sheet("CSH_CON_R1 met")
        assert not _is_met_sheet("CSH_CON_R1")
        assert not _is_met_sheet("R2")
