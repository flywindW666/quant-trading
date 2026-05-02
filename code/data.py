"""Data helpers for the quant trading course."""

from __future__ import annotations

from pathlib import Path
from typing import Iterable

import pandas as pd
import yfinance as yf


def download_yfinance(symbol: str, start: str, end: str | None = None, auto_adjust: bool = False) -> pd.DataFrame:
    """Download one symbol from Yahoo Finance."""
    df = yf.download(symbol, start=start, end=end, auto_adjust=auto_adjust, progress=False)
    if df.empty:
        raise ValueError(f"No data downloaded for {symbol}")
    df = df.sort_index().dropna(how="all")
    return df


def load_or_download_symbol(symbol: str, start: str, end: str | None, cache_dir: str | Path = "data") -> pd.DataFrame:
    """Load symbol from CSV cache, otherwise download and cache."""
    cache_dir = Path(cache_dir)
    cache_dir.mkdir(parents=True, exist_ok=True)
    path = cache_dir / f"{symbol}.csv"

    if path.exists():
        df = pd.read_csv(path, index_col=0, parse_dates=True)
        return df.sort_index()

    df = download_yfinance(symbol, start=start, end=end)
    df.to_csv(path)
    return df


def build_price_matrix(symbols: Iterable[str], start: str, end: str | None = None, price_col: str = "Adj Close", cache_dir: str | Path = "data") -> pd.DataFrame:
    """Return a wide price matrix with symbols as columns."""
    prices = {}
    for symbol in symbols:
        df = load_or_download_symbol(symbol, start, end, cache_dir=cache_dir)
        if price_col not in df.columns:
            raise KeyError(f"{price_col!r} not found for {symbol}; available columns: {list(df.columns)}")
        prices[symbol] = df[price_col]
    price_df = pd.DataFrame(prices).sort_index()
    return price_df.dropna(how="all")


def daily_returns(prices: pd.DataFrame | pd.Series) -> pd.DataFrame | pd.Series:
    """Simple daily returns."""
    return prices.pct_change().fillna(0)
