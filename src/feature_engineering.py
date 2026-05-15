from __future__ import annotations

import numpy as np
import pandas as pd


def add_bid_ask_imbalance(df: pd.DataFrame) -> pd.DataFrame:
    """Add best-level bid-ask imbalance.

    The feature is defined as (bid1q - ask1q) / (bid1q + ask1q).
    When the denominator is zero, the value is set to NaN.
    """
    df = df.copy()
    denominator = df["bid1q"] + df["ask1q"]
    df["bid_ask_imba"] = np.where(
        denominator != 0,
        (df["bid1q"] - df["ask1q"]) / denominator,
        np.nan,
    )
    return df


def reshape_bid1p_wide(df_snapshot: pd.DataFrame) -> pd.DataFrame:
    """Create a wide table of bid1p where columns represent stock ids."""
    out = (
        df_snapshot
        .set_index(["date", "time", "id"])["bid1p"]
        .unstack("id")
        .reset_index()
    )
    out.columns.name = None
    return out


def merge_trade_snapshot(
    df_snapshot: pd.DataFrame,
    df_trade: pd.DataFrame,
) -> pd.DataFrame:
    """Align lower-frequency trade data with higher-frequency snapshot data.

    A left merge is used so that full snapshot coverage is preserved.
    Trade variables are forward-filled within each stock and trading day.
    """
    df = df_snapshot.merge(
        df_trade.drop(columns=["datetime"], errors="ignore"),
        on=["id", "date", "time"],
        how="left",
        validate="one_to_one",
    )

    if len(df) != len(df_snapshot):
        raise ValueError("Merged row count does not match snapshot row count.")

    ffill_cols = ["cum_volume", "cum_amount", "last"]
    df[ffill_cols] = df.groupby(["id", "date"])[ffill_cols].ffill()

    df[["cum_volume", "cum_amount"]] = (
        df[["cum_volume", "cum_amount"]]
        .fillna(0)
        .astype("int64")
    )

    return df


def add_price_features(df: pd.DataFrame) -> pd.DataFrame:
    """Add cumulative high/low and rolling last-price mean features."""
    df = df.copy().sort_values(["id", "date", "datetime"]).reset_index(drop=True)

    df["high"] = df.groupby(["id", "date"])["last"].cummax()
    df["low"] = df.groupby(["id", "date"])["last"].cummin()

    df["rollingLastMean"] = (
        df.groupby(["id", "date"])["last"]
        .transform(lambda x: x.rolling(window=10, min_periods=3).mean())
    )

    return df
