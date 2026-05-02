# Week 10：数据源与工程化

## 本周目标

让策略从 Notebook 走向可运行程序。

Notebook 适合研究，不适合稳定运行。你需要：

- 数据自动更新
- 本地缓存
- 配置文件
- 日志
- 异常处理
- 定时任务

## 1. 数据缓存

不要每次都重新下载全部数据。

简单方案：CSV。

```python
def save_data(df, path):
    df.to_csv(path)

def load_data(path):
    return pd.read_csv(path, index_col=0, parse_dates=True)
```

更稳方案：SQLite。

```python
import sqlite3

conn = sqlite3.connect("market_data.db")
df.to_sql("prices_SPY", conn, if_exists="replace")
```

## 2. 配置文件

把参数放到配置里，不要硬编码。

`config.yaml` 示例：

```yaml
symbols:
  - SPY
  - QQQ
  - TLT
  - GLD
momentum_window: 63
rebalance: monthly
fee_rate: 0.001
```

## 3. 日志

策略运行时必须留下痕迹。

```python
import logging

logging.basicConfig(
    filename="strategy.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

logging.info("Strategy started")
```

## 4. 每日信号生成

程序结构建议：

```text
quant_project/
  data/
  logs/
  reports/
  config.yaml
  fetch_data.py
  signals.py
  backtest.py
  run_daily.py
```

`run_daily.py` 做这些事：

1. 更新数据
2. 计算信号
3. 输出当前持仓建议
4. 记录日志
5. 生成日报

## 5. 异常处理

你要处理：

- 数据源连接失败
- 某个资产数据缺失
- 当天不是交易日
- 价格为 0 或异常跳变
- 文件路径不存在

不要让程序静默失败。

## 6. 本周项目

做一个每日运行脚本：

```bash
python run_daily.py
```

输出：

```text
日期：2026-05-02
策略：ETF Rotation
当前持仓：QQQ
最新信号：继续持有
下次调仓：2026-05-31
风险状态：正常
```

并写入日志文件。
