import numpy as np
import pandas as pd


def classify_last_price(df: pd.DataFrame) -> pd.DataFrame:
    """Classify last traded price into bid/ask order book categories."""
    df = df.copy()
    last = df["last"]
    category = pd.Series(pd.NA, index=df.index, dtype="Int64")

    category.loc[(df["bid1p"] < last) & (last < df["ask1p"])] = 0

    for i in range(1, 5):
        category.loc[
            (df[f"bid{i + 1}p"] < last) & (last <= df[f"bid{i}p"])
        ] = -i

    for i in range(1, 5):
        category.loc[
            (df[f"ask{i}p"] <= last) & (last < df[f"ask{i + 1}p"])
        ] = i

    category.loc[last <= df["bid5p"]] = -5
    category.loc[last >= df["ask5p"]] = 5

    df["last_category"] = category
    return df


def category_proportions(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate category proportions by stock."""
    valid = df[df["last_category"].notna()].copy()

    category_prop = pd.crosstab(
        valid["id"],
        valid["last_category"],
        normalize="index",
    )

    for c in range(-5, 6):
        if c not in category_prop.columns:
            category_prop[c] = 0

    return category_prop[range(-5, 6)]


def detect_free_hole_additions(df_snapshot: pd.DataFrame) -> pd.DataFrame:
    """Detect free-hole additions by comparing current and previous snapshots."""
    base = df_snapshot.sort_values(["id", "date", "datetime"]).copy()

    price_cols = [f"bid{i}p" for i in range(1, 6)] + [f"ask{i}p" for i in range(1, 6)]

    for col in price_cols:
        base[f"prev_{col}"] = base.groupby(["id", "date"])[col].shift(1)

    records = []

    for level in range(1, 6):
        price = base[f"bid{level}p"]
        qty = base[f"bid{level}q"]

        in_previous_range = (price > base["prev_bid5p"]) & (price < base["prev_bid1p"])
        not_in_previous_levels = np.ones(len(base), dtype=bool)

        for j in range(1, 6):
            not_in_previous_levels &= ~np.isclose(
                price,
                base[f"prev_bid{j}p"],
                rtol=0,
                atol=1e-9,
            )

        mask = in_previous_range & not_in_previous_levels & (qty > 0)
        temp = base.loc[mask, ["id", "date", "time"]].copy()
        temp["side"] = "bid"
        temp["price_level"] = level
        temp["price"] = price[mask].values
        temp["quantity"] = qty[mask].values

        if level == 1:
            temp["sizeInFront"] = 0
        else:
            size_front = sum(base[f"bid{j}q"] for j in range(1, level))
            temp["sizeInFront"] = size_front[mask].values

        records.append(temp)

    for level in range(1, 6):
        price = base[f"ask{level}p"]
        qty = base[f"ask{level}q"]

        in_previous_range = (price > base["prev_ask1p"]) & (price < base["prev_ask5p"])
        not_in_previous_levels = np.ones(len(base), dtype=bool)

        for j in range(1, 6):
            not_in_previous_levels &= ~np.isclose(
                price,
                base[f"prev_ask{j}p"],
                rtol=0,
                atol=1e-9,
            )

        mask = in_previous_range & not_in_previous_levels & (qty > 0)
        temp = base.loc[mask, ["id", "date", "time"]].copy()
        temp["side"] = "ask"
        temp["price_level"] = level
        temp["price"] = price[mask].values
        temp["quantity"] = qty[mask].values

        if level == 1:
            temp["sizeInFront"] = 0
        else:
            size_front = sum(base[f"ask{j}q"] for j in range(1, level))
            temp["sizeInFront"] = size_front[mask].values

        records.append(temp)

    if not records:
        return pd.DataFrame(
            columns=["id", "date", "time", "side", "price_level", "price", "quantity", "sizeInFront"]
        )

    free_holes = pd.concat(records, ignore_index=True)
    free_holes["quantity"] = free_holes["quantity"].astype("int64")
    free_holes["sizeInFront"] = free_holes["sizeInFront"].astype("int64")

    return free_holes
