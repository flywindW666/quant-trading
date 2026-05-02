# Week 07：ETF 轮动策略

## 本周目标

做一个多资产低频策略：每月选择近期表现最强的 ETF。

这类策略适合入门，因为：

- 交易频率低
- 逻辑清晰
- 容易加入风控
- 数据要求不高

## 1. 基本逻辑

资产池：SPY、QQQ、TLT、GLD、VNQ 等。

每月月底：

1. 计算每个 ETF 过去 3 个月收益
2. 选择收益最高的一只
3. 下个月持有它
4. 如果所有资产动量都为负，则持有现金或债券 ETF

## 2. 计算动量

```python
momentum_window = 63  # 约 3 个月
prices = price_df  # columns 是不同 ETF
momentum = prices.pct_change(momentum_window)
```

## 3. 月度调仓日期

```python
monthly_dates = prices.resample("M").last().index
```

注意：不同数据源的日期可能不是交易日。更稳妥做法是用每月最后一个实际交易日。

```python
month_end_prices = prices.resample("M").last()
```

## 4. 生成持仓

```python
month_end_momentum = month_end_prices.pct_change(3)
winner = month_end_momentum.idxmax(axis=1)
```

把月度赢家映射到日频持仓：

```python
positions = pd.DataFrame(0, index=prices.index, columns=prices.columns)
for date, asset in winner.dropna().items():
    positions.loc[date, asset] = 1

positions = positions.replace(0, np.nan).ffill().fillna(0)
```

实际代码要更谨慎，因为调仓信号应在下一个交易日生效。

## 5. 防守规则

如果最高动量 <= 0，则持有现金或 TLT。

```python
best_mom = month_end_momentum.max(axis=1)
winner = month_end_momentum.idxmax(axis=1)
winner[best_mom <= 0] = "CASH"
```

现金收益可以设为 0，或者用短债 ETF 代替。

## 6. 策略优缺点

优点：

- 简单稳健
- 低频，成本低
- 有一定趋势跟随属性
- 适合资产配置入门

缺点：

- 可能频繁追涨杀跌
- 极端行情下仍会回撤
- 参数选择有过拟合风险
- ETF 选择本身会影响结果

## 7. 本周项目

实现月度 ETF 轮动策略。

资产池建议：

- SPY：美股大盘
- QQQ：科技成长
- TLT：长期美债
- GLD：黄金
- VNQ：房地产

输出：

- 策略净值
- 买入持有 SPY 的净值
- 每次调仓记录
- 各资产持有时间占比
- 绩效指标

## 8. 思考题

1. 如果资产池里加入太多 ETF，会不会过拟合？
2. 过去 1 个月、3 个月、6 个月动量哪个更稳？
3. 防守资产选现金还是债券，会带来什么差异？
4. 如果一个月内市场暴跌，月度调仓是否反应太慢？
