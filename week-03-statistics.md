# Week 03：统计基础与信号验证

## 本周目标

量化交易的核心不是“我感觉这个指标有效”，而是“数据是否支持这个假设”。

本周你要掌握：

1. 均值、标准差、分布
2. 相关性
3. 回归
4. 假设检验
5. p-value 的直觉理解
6. 样本内 / 样本外
7. 过拟合的基本概念

## 1. 均值和标准差

均值描述中心，标准差描述离散程度。

```python
mean_ret = returns.mean()
std_ret = returns.std()
```

金融收益率通常不是完美正态分布，会有肥尾：极端涨跌比正态分布预期更常见。

## 2. 相关性

相关性衡量两个变量同向变化程度。

```python
corr = asset_a_returns.corr(asset_b_returns)
```

解释：

- 接近 1：高度同向
- 接近 -1：高度反向
- 接近 0：线性关系弱

注意：相关不等于因果。A 和 B 同涨，不代表 A 导致 B 涨。

## 3. 滚动相关性

市场关系会变化，所以要看滚动相关性。

```python
rolling_corr = asset_a_returns.rolling(60).corr(asset_b_returns)
```

资产配置中，相关性突然升高很危险。平时看似分散的资产，在危机里可能一起跌。

## 4. 回归

最简单的线性回归：

```python
import statsmodels.api as sm

X = signal.shift(1).dropna()
y = future_return.loc[X.index]
X = sm.add_constant(X)
model = sm.OLS(y, X).fit()
print(model.summary())
```

你关心：

- 系数方向：正还是负
- t 值：是否显著
- p-value：结果是否可能只是随机噪音
- R²：解释力有多强

金融里 R² 很低很正常。价格很难预测。

## 5. p-value 的直觉

p-value 不是“策略有效的概率”。

它更像是：

> 如果真实世界里这个信号完全没用，那么我们看到当前结果或更极端结果的概率是多少？

p-value 小，只说明“纯随机解释不太舒服”，不代表策略一定可交易。

原因：

- 样本可能有偏
- 测试次数太多
- 交易成本可能吃掉收益
- 未来市场结构可能变化

## 6. 样本内和样本外

把数据分成两段：

- 样本内：用来发现规律、调参数
- 样本外：只用来验证，不再调参

```python
split_date = "2020-01-01"
train = df.loc[:split_date]
test = df.loc[split_date:]
```

如果一个策略样本内很好，样本外很差，通常是过拟合。

## 7. 本周核心练习：动量假设验证

假设：过去 20 天涨得多的资产，未来 5 天是否继续涨？

构造信号：

```python
df["momentum_20"] = df["Adj Close"].pct_change(20)
df["future_ret_5"] = df["Adj Close"].shift(-5) / df["Adj Close"] - 1
```

检查相关性：

```python
valid = df[["momentum_20", "future_ret_5"]].dropna()
print(valid["momentum_20"].corr(valid["future_ret_5"]))
```

分组检验：

```python
valid["group"] = pd.qcut(valid["momentum_20"], 5, labels=False)
print(valid.groupby("group")["future_ret_5"].mean())
```

如果最高动量组未来收益明显更高，说明动量可能有效。

但还不能交易，因为你还没考虑调仓、成本、风险。

## 8. 本周项目：信号研究报告

选一个信号：

- 20 日动量
- 60 日动量
- 20 日波动率
- 成交量变化
- 价格偏离均线程度

写一份报告：

1. 信号定义
2. 你假设它为什么有效
3. 信号与未来收益的相关性
4. 分组收益表现
5. 样本内和样本外是否一致
6. 初步结论：值得继续做成策略吗？

## 9. 常见错误

- 用未来收益构造当前信号。
- 看到相关性 0.03 就说没用；金融预测本来就弱。
- 只看全样本，不看分时间段。
- 不小心调了很多参数，最后只展示最好看的那个。
- 把统计显著误认为交易可行。
