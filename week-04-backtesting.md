# Week 04：手写最小回测框架

## 本周目标

你要写出一个最小但诚实的回测器。它不需要复杂，但必须避免明显作弊。

核心原则：

> 今天收盘后才知道的信号，最早只能明天交易。

## 1. 回测的基本流程

1. 获取价格数据
2. 计算信号
3. 把信号转换为仓位
4. 仓位滞后一日，避免未来函数
5. 计算策略收益
6. 扣除交易成本
7. 输出绩效指标

## 2. 双均线策略

规则：

- 短均线 > 长均线：持有
- 短均线 <= 长均线：空仓

```python
df["ma_short"] = df["Adj Close"].rolling(20).mean()
df["ma_long"] = df["Adj Close"].rolling(60).mean()
df["signal"] = (df["ma_short"] > df["ma_long"]).astype(int)
```

## 3. 信号变成仓位

关键：信号要滞后一日。

```python
df["position"] = df["signal"].shift(1).fillna(0)
df["asset_ret"] = df["Adj Close"].pct_change()
df["strategy_ret"] = df["position"] * df["asset_ret"]
```

为什么要 shift？

因为如果你用今天收盘价计算均线，然后又假设自己能在今天收盘价成交，就是未来函数。

## 4. 加入交易成本

交易发生在仓位变化时：

```python
df["trade"] = df["position"].diff().abs()
fee_rate = 0.001  # 单边 0.1%
df["cost"] = df["trade"] * fee_rate
df["strategy_ret_after_cost"] = df["strategy_ret"] - df["cost"]
```

如果从 0 到 1，交易一次。如果从 1 到 0，也交易一次。

## 5. 最小回测函数

```python
def backtest_ma(df, short_window=20, long_window=60, fee_rate=0.001):
    data = df.copy()
    price = data["Adj Close"]

    data["ma_short"] = price.rolling(short_window).mean()
    data["ma_long"] = price.rolling(long_window).mean()
    data["signal"] = (data["ma_short"] > data["ma_long"]).astype(int)
    data["position"] = data["signal"].shift(1).fillna(0)

    data["asset_ret"] = price.pct_change().fillna(0)
    data["trade"] = data["position"].diff().abs().fillna(0)
    data["cost"] = data["trade"] * fee_rate
    data["strategy_ret"] = data["position"] * data["asset_ret"] - data["cost"]
    data["equity"] = (1 + data["strategy_ret"]).cumprod()

    return data
```

## 6. 和买入持有比较

策略必须有基准。

```python
df["buy_hold"] = (1 + df["asset_ret"]).cumprod()

plt.plot(df.index, df["equity"], label="MA Strategy")
plt.plot(df.index, df["buy_hold"], label="Buy & Hold")
plt.legend()
plt.grid(True)
plt.show()
```

如果你的策略跑不过买入持有，也不一定没价值。它可能回撤更低。反过来，跑赢了也不代表一定好。

## 7. 回测检查清单

每次回测都问：

- 是否使用未来数据？
- 信号是否滞后一日？
- 是否扣手续费？
- 是否考虑滑点？
- 是否有基准？
- 是否看最大回撤？
- 是否有足够长样本？
- 参数是不是只挑最好看的？

## 8. 本周项目

做一个双均线回测器，支持：

- 参数：短均线、长均线、手续费
- 输出：收益曲线、回撤曲线、绩效指标
- 对比：买入持有

至少测试：

- 5/20
- 10/60
- 20/120

## 9. 常见错误

- 没有 `shift(1)`。
- 手续费只在买入时扣，卖出时忘扣。
- 忽略空仓期间收益为 0。
- 对单一资产过度调参。
- 只展示最终净值，不展示回撤。
