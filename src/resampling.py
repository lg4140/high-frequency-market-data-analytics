from __future__ import annotations

import numpy as np
import pandas as pd


def coefficient_of_variation(x: pd.Series) -> float:
    """Return coefficient of variation: standard deviation divided by mean."""
    if len(x) == 0 or x.mean() == 0:
        return np.nan
    return float(x.std() / x.mean())


def count_price_changes(x: pd.Series) -> int:
    """Count how many times a price changes within a sequence."""
    return int(x.diff().fillna(0).ne(0).sum())


def downsample_one_group(key, group: pd.DataFrame) -> pd.DataFrame:
    """Down-sample one stock-date group to 10-minute frequency."""
    stock_id, trading_date = key
    group = group.sort_values("datetime").set_index("datetime")

    resampled = group.resample("10min", closed="right", label="right")
    out = resampled.last()

    out["maxBid1p"] = resampled["bid1p"].max()
    out["minBid1p"] = resampled["bid1p"].min()
    out["timesBid1pChanged"] = resampled["bid1p"].apply(count_price_changes)
    out["coefBid1p"] = resampled["bid1p"].apply(coefficient_of_variation)

    out = out.dropna(subset=["bid1p"]).reset_index()
    out["id"] = int(stock_id)
    out["date"] = int(trading_date)
    out["time"] = out["datetime"].dt.strftime("%H:%M:%S")

    return out


def downsample_market_data(df: pd.DataFrame) -> pd.DataFrame:
    """Down-sample all stock-date groups to 10-minute frequency."""
    downsampled = []

    for key, group in df.groupby(["id", "date"]):
        downsampled.append(downsample_one_group(key, group))

    if not downsampled:
        return pd.DataFrame()

    return (
        pd.concat(downsampled, ignore_index=True)
        .sort_values(["id", "date", "datetime"])
        .reset_index(drop=True)
    )
