from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def plot_cumulative_return_liquidity(
    df_down: pd.DataFrame,
    stock_id: int,
    trading_date: int,
    save_path: str | Path | None = None,
):
    """Plot cumulative bid/ask returns and best-level bid/ask quantities."""
    plot_data = df_down[
        (df_down["id"] == stock_id) & (df_down["date"] == trading_date)
    ].copy()

    if plot_data.empty:
        raise ValueError("No data found for the selected stock and date.")

    plot_data["bid1p_cum_ret"] = plot_data["bid1p"] / plot_data["bid1p"].iloc[0] - 1
    plot_data["ask1p_cum_ret"] = plot_data["ask1p"] / plot_data["ask1p"].iloc[0] - 1

    fig, axes = plt.subplots(
        2,
        1,
        figsize=(16, 9),
        sharex=True,
        gridspec_kw={"height_ratios": [2, 1]},
    )

    axes[0].plot(plot_data["datetime"], plot_data["ask1p_cum_ret"], label="ask1p")
    axes[0].plot(plot_data["datetime"], plot_data["bid1p_cum_ret"], label="bid1p")
    axes[0].axhline(0, linestyle="dashdot", linewidth=1)
    axes[0].set_ylabel("bid1/ask1 cumulative return")
    axes[0].set_title(f"Cumulative Return and Liquidity: Stock {stock_id}, {trading_date}")
    axes[0].legend()

    # Width in days because matplotlib stores datetimes as days.
    bar_width = 0.003
    axes[1].bar(
        plot_data["datetime"] - pd.Timedelta(minutes=1),
        plot_data["ask1q"] / 1000,
        width=bar_width,
        label="ask1q",
    )
    axes[1].bar(
        plot_data["datetime"] + pd.Timedelta(minutes=1),
        plot_data["bid1q"] / 1000,
        width=bar_width,
        label="bid1q",
    )

    for _, row in plot_data.iterrows():
        axes[1].text(
            row["datetime"] - pd.Timedelta(minutes=1),
            row["ask1q"] / 1000,
            f'{row["ask1q"] / 1000:.2f}',
            ha="center",
            va="bottom",
            fontsize=7,
        )
        axes[1].text(
            row["datetime"] + pd.Timedelta(minutes=1),
            row["bid1q"] / 1000,
            f'{row["bid1q"] / 1000:.2f}',
            ha="center",
            va="bottom",
            fontsize=7,
        )

    axes[1].set_ylabel("bid1/ask1 quantity (K)")
    axes[1].set_xlabel("Time")
    axes[1].legend()

    plt.tight_layout()

    if save_path:
        save_path = Path(save_path)
        save_path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(save_path, dpi=150, bbox_inches="tight")

    return fig, axes
