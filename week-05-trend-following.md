# Week 05：趋势跟踪策略

## 本周目标

理解趋势跟踪的核心逻辑：涨的继续涨，跌的继续跌。它不预测顶部和底部，只试图吃中间一段。

趋势跟踪适合：

- 有明显中长期趋势的市场
- 商品、指数、部分 ETF
- 多资产组合

不适合：

- 长期横盘震荡
- 成本很高的高频切换
- 流动性差的资产

## 1. 三种趋势信号

### 均线交叉

短均线上穿长均线买入，下穿卖出。

### 价格突破

价格突破过去 N 日最高点买入。

```python
df["high_n"] = df["Adj Close"].rolling(60).max()
df["signal"] = (df["Adj Close"] > df["high_n"].shift(1)).astype(int)
```

### 动量排序

过去 N 日收益高，说明趋势强。

```python
df["momentum"] = df["Adj Close"].pct_change(60)
```

## 2. 趋势过滤器

趋势策略可以加入过滤器：

- 价格在 200 日均线之上才交易
- 市场波动率过高时降低仓位
- 大盘趋势向下时不做多股票

例：

```python
df["ma_200"] = df["Adj Close"].rolling(200).mean()
df["trend_filter"] = df["Adj Close"] > df["ma_200"]
```

## 3. 参数敏感性

不要只测一个参数。做参数网格：

```python
results = []
for short in [5, 10, 20, 40]:
    for long in [60, 120, 200]:
        if short >= long:
            continue
        bt = backtest_ma(df, short, long)
        perf = performance_report(bt["strategy_ret"])
        results.append({"short": short, "long": long, **perf})

result_df = pd.DataFrame(results)
```

如果只有某一个参数赚钱，附近参数都很差，那大概率是过拟合。

## 4. 趋势策略的典型特征

优点：

- 容易理解
- 不需要预测具体价格
- 能避开部分大跌
- 在大趋势中表现好

缺点：

- 横盘会反复假突破
- 经常买得晚、卖得晚
- 胜率可能不高
- 依赖少数大行情贡献收益

## 5. 本周项目：趋势策略参数热力图

目标：比较不同均线参数的夏普或 Calmar。

输出：

- 参数表格
- 热力图
- 最佳参数
- 附近参数是否稳定

思考：

- 最佳参数是否明显孤立？
- 使用更长样本后结果是否变化？
- 加入手续费后是否还有效？

## 6. 延伸阅读

关键词：

- Time Series Momentum
- Trend Following
- Dual Momentum
- Moving Average Timing

你可以搜索 AQR 的公开文章：`A Century of Evidence on Trend-Following Investing`。
