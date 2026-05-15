from __future__ import annotations

from pathlib import Path
from typing import Iterable

import pandas as pd


KEY_COLUMNS = ["id", "date", "time"]


def read_all_csv(folder: str | Path) -> pd.DataFrame:
    """Read and combine all CSV files under a folder.

    The function removes redundant index columns, creates a unified datetime
    column, and sorts records by stock id, date, and timestamp.
    """
    folder = Path(folder)
    files = sorted(folder.rglob("*.csv"))

    if not files:
        raise FileNotFoundError(f"No CSV files found in {folder}")

    frames = []

    for file in files:
        temp = pd.read_csv(file)
        temp = temp.drop(columns=["Unnamed: 0"], errors="ignore")
        frames.append(temp)

    df = pd.concat(frames, ignore_index=True)
    return add_datetime_and_sort(df)


def add_datetime_and_sort(df: pd.DataFrame) -> pd.DataFrame:
    """Add a datetime column and sort market data chronologically."""
    df = df.copy()
    df["datetime"] = pd.to_datetime(
        df["date"].astype(str) + " " + df["time"].astype(str)
    )
    return df.sort_values(["id", "date", "datetime"]).reset_index(drop=True)


def validate_required_columns(df: pd.DataFrame, required_columns: Iterable[str]) -> None:
    """Raise a clear error if required columns are missing."""
    required_columns = list(required_columns)
    missing = [col for col in required_columns if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")


def validate_market_data(
    df: pd.DataFrame,
    key_cols: Iterable[str] = KEY_COLUMNS,
) -> dict:
    """Return basic data quality diagnostics for market data."""
    key_cols = list(key_cols)
    return {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "duplicated_keys": int(df.duplicated(key_cols).sum()),
        "missing_values": df.isna().sum().to_dict(),
    }
