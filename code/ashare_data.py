"""A-share data helpers using akshare.

AkShare interfaces may change. Treat this module as a learning adapter:
if an API breaks, check https://akshare.akfamily.xyz/ and update the function.
"""

from __future__ import annotations

from pathlib import Path
from typing import Iterable

import pandas as pd


def _normalize_akshare_hist(df: pd.DataFrame) -> pd.DataFrame:
    """Normalize common akshare Chinese column names to OHLCV-like English names."""
    rename = {
        "日期": "Date",
        "开盘": "Open",
        "收盘": "Close",
        "最高": "High",
        "最低": "Low",
        "成交量": "Volume",
        "成交额": "Amount",
        "振幅": "Amplitude",
        "涨跌幅": "PctChange",
        "涨跌额": "Change",
        "换手率": "Turnover",
    }
    out = df.rename(columns=rename).copy()
    if "Date" not in out.columns:
        raise KeyError(f"Cannot find date column in akshare dataframe: {list(df.columns)}")
    out["Date"] = pd.to_datetime(out["Date"])
    out = out.set_index("Date").sort_index()
    return out


def download_a_stock(symbol: str, start: str, end: str | None = None, adjust: str = "qfq") -> pd.DataFrame:
    """Download A-share daily data.

    symbol example: "600519".
    start/end format: "YYYYMMDD" or "YYYY-MM-DD".
    adjust: "qfq" for forward adjusted, "hfq" for backward adjusted, "" for raw.
    """
    import akshare as ak

    start_date = start.replace("-", "")
    end_date = (end or pd.Timestamp.today().strftime("%Y%m%d")).replace("-", "")
    raw = ak.stock_zh_a_hist(symbol=symbol, period="daily", start_date=start_date, end_date=end_date, adjust=adjust)
    if raw.empty:
        raise ValueError(f"No A-share data downloaded for {symbol}")
    return _normalize_akshare_hist(raw)


def download_cn_fund_etf(symbol: str, start: str, end: str | None = None, adjust: str = "qfq") -> pd.DataFrame:
    """Download China ETF/fund daily data from akshare.

    symbol example: "510300" for 沪深300ETF, "510500", "159915".
    """
    import akshare as ak

    start_date = start.replace("-", "")
    end_date = (end or pd.Timestamp.today().strftime("%Y%m%d")).replace("-", "")
    raw = ak.fund_etf_hist_em(symbol=symbol, period="daily", start_date=start_date, end_date=end_date, adjust=adjust)
    if raw.empty:
        raise ValueError(f"No ETF data downloaded for {symbol}")
    return _normalize_akshare_hist(raw)


def load_or_download_cn_etf(symbol: str, start: str, end: str | None, cache_dir: str | Path = "data/cn_etf") -> pd.DataFrame:
    cache_dir = Path(cache_dir)
    cache_dir.mkdir(parents=True, exist_ok=True)
    path = cache_dir / f"{symbol}.csv"
    if path.exists():
        return pd.read_csv(path, index_col=0, parse_dates=True).sort_index()
    df = download_cn_fund_etf(symbol, start, end)
    df.to_csv(path)
    return df


def build_cn_etf_price_matrix(symbols: Iterable[str], start: str, end: str | None = None, price_col: str = "Close", cache_dir: str | Path = "data/cn_etf") -> pd.DataFrame:
    prices = {}
    for symbol in symbols:
        df = load_or_download_cn_etf(symbol, start, end, cache_dir=cache_dir)
        if price_col not in df.columns:
            raise KeyError(f"{price_col!r} not found for {symbol}; available columns: {list(df.columns)}")
        prices[symbol] = df[price_col]
    return pd.DataFrame(prices).sort_index().dropna(how="all")
