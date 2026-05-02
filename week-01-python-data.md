# Week 01：Python 与金融数据处理

## 本周目标

你要做到：

1. 能读入一份价格数据
2. 能按日期排序和清洗
3. 能计算每日收益率
4. 能画价格曲线和累计收益曲线
5. 能写出一个最小的“资产收益分析器”

量化交易不是从策略开始，而是从数据开始。数据错了，后面所有模型都只是漂亮的垃圾。

## 1. 金融价格数据长什么样

最常见的数据格式是 OHLCV：

| 字段 | 含义 |
|---|---|
| Open | 开盘价 |
| High | 最高价 |
| Low | 最低价 |
| Close | 收盘价 |
| Adj Close | 复权收盘价 |
| Volume | 成交量 |

对初学者来说，先用日线数据，不碰分钟线和 tick 数据。

重点：

- 回测长期策略时，一般优先用复权价格。
- 成交量很重要，但第一阶段先别把它放进策略。
- 日期必须是时间索引，并且严格升序排列。

## 2. 获取数据

示例：用 `yfinance` 获取 SPY 数据。

```python
import yfinance as yf

symbol = "SPY"
df = yf.download(symbol, start="2015-01-01", end="2025-01-01")
print(df.head())
print(df.tail())
```

如果你研究 A 股，可以先用 `akshare`：

```python
import akshare as ak

# 示例：获取某只 A 股前复权日线数据
# 注意 akshare 接口可能变化，实际以官方文档为准
stock_df = ak.stock_zh_a_hist(symbol="600519", period="daily", start_date="20150101", adjust="qfq")
print(stock_df.head())
```

## 3. 清洗数据

你至少要做这些事：

```python
import pandas as pd

# 确保日期是 datetime
# 如果 Date 是普通列：
# df["Date"] = pd.to_datetime(df["Date"])
# df = df.set_index("Date")

# 按时间升序
df = df.sort_index()

# 删除完全空行
df = df.dropna(how="all")

# 检查缺失值
print(df.isna().sum())

# 看索引是否重复
print(df.index.duplicated().sum())
```

金融数据里，缺失不是小事。停牌、节假日、数据源异常，都可能造成缺失。初学阶段先删除缺失值，但要知道这可能引入偏差。

## 4. 计算收益率

简单收益率：

```python
df["ret"] = df["Adj Close"].pct_change()
```

对数收益率：

```python
import numpy as np

df["log_ret"] = np.log(df["Adj Close"] / df["Adj Close"].shift(1))
```

两者区别：

- 简单收益率直观，适合展示账户收益。
- 对数收益率数学性质更好，适合某些统计建模。
- 初学阶段用简单收益率即可。

## 5. 计算累计收益

```python
df["cum_ret"] = (1 + df["ret"]).cumprod() - 1
```

如果初始资金为 1：

```python
df["equity"] = (1 + df["ret"]).cumprod()
```

`equity` 就是净值曲线。

## 6. 画图

```python
import matplotlib.pyplot as plt

plt.figure(figsize=(12, 5))
plt.plot(df.index, df["Adj Close"])
plt.title("Adjusted Close Price")
plt.grid(True)
plt.show()

plt.figure(figsize=(12, 5))
plt.plot(df.index, df["equity"])
plt.title("Equity Curve")
plt.grid(True)
plt.show()
```

第一张图看价格，第二张图看持有该资产的净值。

## 7. 小项目：资产收益分析器

写一个函数：输入价格数据，输出：

- 起始日期
- 结束日期
- 总收益率
- 年化收益率
- 年化波动率
- 最大回撤
- 夏普比率

本周先实现前 4 个，最大回撤和夏普放到 Week 02 深入。

```python
def analyze_asset(df, price_col="Adj Close"):
    data = df.copy().dropna(subset=[price_col])
    data["ret"] = data[price_col].pct_change()
    data = data.dropna()

    total_return = data[price_col].iloc[-1] / data[price_col].iloc[0] - 1
    days = (data.index[-1] - data.index[0]).days
    annual_return = (1 + total_return) ** (365 / days) - 1

    return {
        "start": data.index[0],
        "end": data.index[-1],
        "total_return": total_return,
        "annual_return": annual_return,
    }
```

## 8. 本周作业

1. 下载至少 3 个资产的数据：例如 SPY、QQQ、TLT。
2. 画出它们的价格曲线。
3. 画出它们的累计收益曲线。
4. 用 `analyze_asset` 比较谁收益最高。
5. 写 200 字复盘：你看到的收益差异是否稳定？哪只资产波动更大？

## 9. 常见错误

- 忘记按日期排序。
- 用 `Close` 而不是 `Adj Close` 做长期回测。
- 没有处理缺失值。
- 把收益率中的第一个 NaN 当成 0。
- 看价格图得出“涨得多就是好资产”的结论，但没看回撤和波动。

## 10. 本周验收标准

你能回答：

- 什么是 OHLCV？
- 为什么要用复权价格？
- 如何计算每日收益率？
- 净值曲线和价格曲线有什么区别？
- `pct_change()` 做了什么？
