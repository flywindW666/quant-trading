# Week 02：收益、波动、回撤、夏普

## 本周目标

你要学会判断一个资产或策略的风险收益表现，而不是只看“赚了多少”。

本周重点指标：

1. 总收益率
2. 年化收益率
3. 年化波动率
4. 最大回撤
5. 夏普比率
6. 回撤曲线

量化里，一个策略如果年化 30%，最大回撤 80%，不叫好策略，叫情绪炸弹。

## 1. 总收益率

如果初始净值是 1，最终净值是 1.5，总收益率就是 50%。

```python
total_return = equity.iloc[-1] / equity.iloc[0] - 1
```

问题：总收益率没有考虑时间。3 年赚 50% 和 10 年赚 50% 完全不是一回事。

## 2. 年化收益率

常用计算：

```python
years = (df.index[-1] - df.index[0]).days / 365
annual_return = (1 + total_return) ** (1 / years) - 1
```

如果用日收益率，也可以：

```python
annual_return = (1 + daily_ret.mean()) ** 252 - 1
```

但更稳妥的是基于净值曲线算 CAGR。

## 3. 年化波动率

日收益率标准差乘以 `sqrt(252)`：

```python
annual_vol = df["ret"].std() * (252 ** 0.5)
```

波动率衡量收益上下波动程度。它不是亏损，但它会影响你的持有体验。

## 4. 最大回撤

最大回撤回答：从历史高点跌到低点，最多跌了多少？

```python
equity = (1 + df["ret"]).cumprod()
running_max = equity.cummax()
drawdown = equity / running_max - 1
max_drawdown = drawdown.min()
```

画回撤曲线：

```python
import matplotlib.pyplot as plt

plt.figure(figsize=(12, 4))
plt.plot(drawdown.index, drawdown)
plt.title("Drawdown")
plt.grid(True)
plt.show()
```

回撤比波动更贴近人的痛感。亏 30% 以后需要涨 42.9% 才能回本。

## 5. 夏普比率

夏普比率衡量单位风险获得的超额收益。

简化版：

```python
risk_free_rate = 0.02
sharpe = (annual_return - risk_free_rate) / annual_vol
```

更常见的日频写法：

```python
daily_rf = risk_free_rate / 252
excess_daily_ret = df["ret"] - daily_rf
sharpe = excess_daily_ret.mean() / excess_daily_ret.std() * (252 ** 0.5)
```

粗略判断：

- 夏普 < 0.5：一般
- 0.5–1：可以研究
- 1–2：不错
- >2：非常好，需要怀疑是否过拟合或漏算成本

## 6. Calmar Ratio

Calmar = 年化收益率 / 最大回撤绝对值。

```python
calmar = annual_return / abs(max_drawdown)
```

如果一个策略年化 15%，最大回撤 10%，Calmar = 1.5。

这个指标对趋势策略尤其有用。

## 7. 完整绩效函数

```python
import numpy as np

def performance_report(returns, risk_free_rate=0.02):
    returns = returns.dropna()
    equity = (1 + returns).cumprod()

    total_return = equity.iloc[-1] - 1
    years = len(returns) / 252
    annual_return = equity.iloc[-1] ** (1 / years) - 1
    annual_vol = returns.std() * np.sqrt(252)

    running_max = equity.cummax()
    drawdown = equity / running_max - 1
    max_drawdown = drawdown.min()

    daily_rf = risk_free_rate / 252
    excess = returns - daily_rf
    sharpe = excess.mean() / excess.std() * np.sqrt(252)

    calmar = annual_return / abs(max_drawdown) if max_drawdown != 0 else np.nan

    return {
        "total_return": total_return,
        "annual_return": annual_return,
        "annual_vol": annual_vol,
        "max_drawdown": max_drawdown,
        "sharpe": sharpe,
        "calmar": calmar,
    }
```

## 8. 本周项目：资产体检报告

做一个函数：

```python
def asset_health_report(symbol, start, end):
    ...
```

输出：

- 价格图
- 净值图
- 回撤图
- 绩效指标表格

比较至少 3 个资产，例如：

- SPY：美股大盘
- QQQ：纳斯达克
- TLT：长期美债
- GLD：黄金 ETF

## 9. 思考题

1. 年化收益最高的资产，最大回撤一定最小吗？
2. 夏普高的资产，是否一定适合长期持有？
3. 最大回撤发生在哪段时间？当时市场发生了什么？
4. 如果一个策略年化 20%，最大回撤 50%，你敢用多少资金？

## 10. 常见错误

- 用算术平均日收益估算长期收益，忽略复利。
- 年化波动率忘记乘 `sqrt(252)`。
- 最大回撤用价格而不是净值算。
- 看到夏普高就认为一定好，忽略交易成本和样本外表现。
