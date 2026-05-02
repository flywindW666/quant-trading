# A 股数据源指南

## 1. AkShare

优点：免费、接口多、适合学习。

缺点：接口可能变化，稳定性不如商业数据源。

安装：

```bash
pip install akshare
```

ETF 示例：

```python
import akshare as ak

df = ak.fund_etf_hist_em(
    symbol="510300",
    period="daily",
    start_date="20150101",
    end_date="20250101",
    adjust="qfq",
)
print(df.head())
```

## 2. Tushare

优点：结构化程度更好，适合严肃研究。

缺点：需要 token，部分数据有积分要求。

## 3. 商业数据源

如果未来做严肃实盘，应该考虑更稳定的数据源。学习阶段不必一开始花钱。

## 4. 数据质量检查清单

每次拿到数据先检查：

- 日期是否连续或符合交易日历
- 是否有重复日期
- 是否有缺失价格
- 成交量是否异常为 0
- 是否使用复权价格
- 是否有异常跳变
- 是否和另一个数据源抽样对比过
