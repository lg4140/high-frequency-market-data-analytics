# High-Frequency Market Data Engineering & Limit Order Book Analytics

## Project Overview

This project presents a reusable Python workflow for processing high-frequency market data, aligning multi-frequency trading records, engineering market microstructure features, and analyzing limit order book dynamics.

The workflow is designed for two common data sources in market microstructure analytics:

- **Limit order book snapshots** with bid/ask prices and quantities across multiple price levels.
- **Trade records** with cumulative volume, cumulative amount, and last traded price.

> **Confidentiality Note:** The original dataset and task materials are not included. This repository is a sanitized portfolio version that uses generic code structure and synthetic demo data only.

## Analytical Context

High-frequency financial data often comes from multiple sources and different update frequencies. Order book snapshots may update every few seconds, while trade records may update at a lower frequency. To support downstream research, these datasets need to be cleaned, validated, aligned, and transformed into structured analytical features.

This project focuses on:

- Data quality validation
- Multi-frequency market data alignment
- Limit order book feature engineering
- Intraday liquidity and price movement analysis
- Order book event detection
- Reusable, modular Python code for market data analytics

## Expected Input Schema

### Snapshot Data

Order book snapshot records should include:

- `id`: stock identifier
- `date`: trading date
- `time`: timestamp
- `bid1p` to `bid5p`: bid-side price levels
- `ask1p` to `ask5p`: ask-side price levels
- `bid1q` to `bid5q`: bid-side quantities
- `ask1q` to `ask5q`: ask-side quantities

### Trade Data

Trade records should include:

- `id`: stock identifier
- `date`: trading date
- `time`: timestamp
- `cum_volume`: cumulative traded volume
- `cum_amount`: cumulative traded amount
- `last`: last traded price

## Methodology

### 1. Data Ingestion and Validation

- Load multiple snapshot and trade files across stocks and trading days.
- Remove redundant index columns.
- Create a unified `datetime` column for chronological sorting and resampling.
- Check duplicate keys based on `id`, `date`, and `time`.
- Validate missing values and row-level consistency.

### 2. Snapshot Reshaping

- Reshape best bid price data from long format to wide format using `pd.unstack`.
- Create a table where each row represents a unique `(date, time)` pair and each column represents one stock's `bid1p`.

### 3. Bid-Ask Imbalance Analysis

Bid-ask imbalance is calculated as:

```python
bid_ask_imba = (bid1q - ask1q) / (bid1q + ask1q)
```

This feature measures relative liquidity pressure between the best bid and best ask levels.

### 4. Trade-Snapshot Alignment

- Merge lower-frequency trade data with higher-frequency snapshot data using timestamp keys.
- Use group-level forward filling within each stock and trading day.
- Preserve complete snapshot coverage after merging.

### 5. Feature Engineering

Market microstructure features include:

- Bid-ask imbalance
- Cumulative intraday high and low of last price
- Rolling last-price mean
- 10-minute maximum and minimum best bid price
- Bid-price change frequency
- Bid-price coefficient of variation

### 6. Time-Based Down-Sampling

- Down-sample high-frequency data into 10-minute intervals using `pd.resample`.
- Keep the last snapshot of each interval.
- Extract interval-level price, volatility, and liquidity indicators.

### 7. Visualization

- Visualize cumulative bid/ask returns.
- Compare price movement with best-level bid/ask liquidity.
- Add annotated bar charts for liquidity quantities.

## Demo Visualization

The figure below shows cumulative bid/ask returns and best-level bid/ask liquidity using synthetic demo data.

![Cumulative Return and Liquidity](figures/cumulative_return_liquidity_demo.png)

### 8. Last-Price Order Book Classification

Classify the last traded price into order book categories from `-5` to `5`:

- Negative categories represent bid-side levels.
- Positive categories represent ask-side levels.
- Category `0` represents prices inside the bid-ask spread.

### 9. Free-Hole Addition Detection

Detect newly appearing liquidity within previously empty order book price levels by comparing each snapshot with the previous snapshot.

For each detected event, the workflow records:

- Stock id
- Date and time
- Bid/ask side
- Price level
- Price
- Quantity
- Size in front

## Repository Structure

```text
src/
  __init__.py
  data_loader.py
  feature_engineering.py
  resampling.py
  visualization.py
  order_book_analysis.py
  sample_data_generator.py

notebooks/
  market_data_analytics_demo.ipynb

figures/
  cumulative_return_liquidity_demo.png

sample_data/
  README.md
```

## Tech Stack

- Python
- pandas
- NumPy
- Matplotlib
- Jupyter Notebook

## How to Run

1. Clone the repository.
2. Create an environment and install dependencies:

```bash
pip install -r requirements.txt
```

3. Open the demo notebook:

```bash
jupyter notebook notebooks/market_data_analytics_demo.ipynb
```

The demo notebook generates synthetic high-frequency market data in memory. No proprietary data is required.

## Key Takeaways

- Built an end-to-end market data processing workflow for high-frequency order book and trade data.
- Aligned multi-frequency market data while preserving full snapshot coverage.
- Generated interpretable market microstructure features for intraday price and liquidity analysis.
- Identified order book liquidity patterns through last-price classification and free-hole addition detection.
- Packaged the workflow into reusable Python modules suitable for analytics and research workflows.
