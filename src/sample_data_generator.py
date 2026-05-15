import numpy as np
import pandas as pd

from .data_loader import add_datetime_and_sort


def generate_synthetic_market_data(
    n_stocks: int = 3,
    dates: list[int] | None = None,
    n_snapshots: int = 36,
    seed: int = 42,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Generate synthetic snapshot and trade data for demo purposes.

    The generated data follows the same general schema as limit order book
    snapshot data and trade data. It is not based on any proprietary dataset.
    """
    rng = np.random.default_rng(seed)

    if dates is None:
        dates = [20210104]

    snapshot_rows = []
    trade_rows = []

    for trading_date in dates:
        base_date = pd.to_datetime(str(trading_date), format="%Y%m%d")
        times = pd.date_range(
            base_date + pd.Timedelta(hours=9, minutes=30),
            periods=n_snapshots,
            freq="3min",
        )

        for stock_id in range(1, n_stocks + 1):
            mid = 50 + stock_id * 20 + rng.normal(0, 0.5)
            cum_volume = 0
            cum_amount = 0.0
            last = np.nan

            for idx, dt in enumerate(times):
                mid += rng.normal(0, 0.08)
                spread = 0.02 + rng.uniform(0, 0.03)
                tick = 0.01

                bid1 = np.round(mid - spread / 2, 2)
                ask1 = np.round(mid + spread / 2, 2)

                row = {
                    "id": stock_id,
                    "date": trading_date,
                    "time": dt.strftime("%H:%M:%S"),
                }

                for level in range(5, 0, -1):
                    row[f"bid{level}p"] = np.round(bid1 - (level - 1) * tick, 2)
                for level in range(1, 6):
                    row[f"ask{level}p"] = np.round(ask1 + (level - 1) * tick, 2)

                for level in range(5, 0, -1):
                    row[f"bid{level}q"] = int(rng.integers(100, 9000))
                for level in range(1, 6):
                    row[f"ask{level}q"] = int(rng.integers(100, 9000))

                snapshot_rows.append(row)

                # Lower-frequency trade records: one trade every 5 snapshots.
                if idx % 5 == 0:
                    last = np.round(rng.choice([bid1, ask1, mid]), 2)
                    volume = int(rng.integers(100, 5000))
                    cum_volume += volume
                    cum_amount += volume * last

                    trade_rows.append(
                        {
                            "id": stock_id,
                            "date": trading_date,
                            "time": dt.strftime("%H:%M:%S"),
                            "cum_volume": cum_volume,
                            "cum_amount": int(cum_amount),
                            "last": last,
                        }
                    )

    df_snapshot = add_datetime_and_sort(pd.DataFrame(snapshot_rows))
    df_trade = add_datetime_and_sort(pd.DataFrame(trade_rows))

    return df_snapshot, df_trade
