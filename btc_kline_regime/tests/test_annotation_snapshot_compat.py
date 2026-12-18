"""Checking the persisted feature payload independently of classifier changes."""
from datetime import UTC, datetime

from btc_kline_regime.calculation.models import FeatureSnapshot

from .helpers import feature_snapshot


def test_read_old_and_current_range_statistics():
    now = datetime(2026, 12, 17, tzinfo=UTC)
    values = feature_snapshot().to_dict()
    extra = dict(range_mean_window=7, range_window_low=94.0, range_window_high=106.0,
                 range_mean_close=100.0, range_mean_pct=0.12)
    old = {k: v for k, v in values.items() if k not in extra and k != "as_of_time"}
    restored = FeatureSnapshot(as_of_time=now, **old)
    assert restored.range_mean_pct == 0.0
    assert restored.range_mean_window == 7
    current = FeatureSnapshot(as_of_time=now, **old, **extra)
    assert all(getattr(current, k) == v for k, v in extra.items())
