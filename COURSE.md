# 量化交易入门课程导航

这份课程不是为了让你快速找到一个“稳赚策略”，而是让你建立完整研究流程：

> 数据 → 指标 → 假设 → 回测 → 风控 → 样本外 → 模拟盘 → 复盘。

## 如何使用

### 如果你是第一次学

按顺序读：

1. `week-01-python-data.md`
2. `notebooks/week-01.ipynb`
3. `labs/week-01-lab.md`
4. 自己写代码完成作业
5. 看 `solutions/week-01-solution.py` 对照思路

每周都这样走。

### 如果你想直接跑项目

先跑：

```bash
python code/week04_ma_backtest_demo.py
python code/week07_etf_rotation_demo.py
python final_strategy/run_daily.py
```

### 如果你主要看 A 股

先读：

- `a-share/README.md`
- `docs/a-share-data-guide.md`

再跑：

```bash
python code/week07_cn_etf_rotation_demo.py
```

## 课程地图

| 周 | 主题 | 讲义 | Notebook | 练习 | 代码 |
|---|---|---|---|---|---|
| 01 | Python 与数据 | `week-01-python-data.md` | `notebooks/week-01.ipynb` | `labs/week-01-lab.md` | `code/week01_starter.py` |
| 02 | 风险指标 | `week-02-risk-metrics.md` | `notebooks/week-02.ipynb` | 待补 | `code/performance.py` |
| 03 | 统计验证 | `week-03-statistics.md` | `notebooks/week-03.ipynb` | 待补 | Notebook 内 |
| 04 | 手写回测 | `week-04-backtesting.md` | `notebooks/week-04.ipynb` | `labs/week-04-lab.md` | `code/backtest.py` |
| 05 | 趋势跟踪 | `week-05-trend-following.md` | `notebooks/week-05.ipynb` | 待补 | `code/backtest.py` |
| 06 | 均值回归 | `week-06-mean-reversion.md` | `notebooks/week-06.ipynb` | 待补 | `code/backtest.py` |
| 07 | ETF 轮动 | `week-07-etf-rotation.md` | `notebooks/week-07.ipynb` | 待补 | `code/rotation.py` |
| 08 | 过拟合 | `week-08-overfitting.md` | `notebooks/week-08.ipynb` | 待补 | Notebook 内 |
| 09 | 风控 | `week-09-risk-management.md` | `notebooks/week-09.ipynb` | 待补 | `code/risk.py` |
| 10 | 工程化 | `week-10-data-engineering.md` | `notebooks/week-10.ipynb` | 待补 | `final_strategy/run_daily.py` |
| 11 | 模拟盘 | `week-11-paper-trading.md` | `notebooks/week-11.ipynb` | 待补 | `code/paper_account.py` |
| 12 | 最终项目 | `week-12-final-project.md` | `notebooks/week-12.ipynb` | 待补 | `final_strategy/` |

## 学习原则

1. 每个策略必须有基准。
2. 每个回测必须扣成本。
3. 每个信号必须说明为什么可能有效。
4. 每个漂亮结果都要先怀疑过拟合。
5. 每次调参都要记录，不要只保留最好看的结果。
6. 能跑模拟盘之前，不考虑实盘。

## 最终交付物

完成课程时，你应该拥有：

- 一个完整策略研究报告
- 一个能每日运行的模拟信号脚本
- 一份交易日志
- 一份账户净值日志
- 一套实盘前检查清单

## Bonus

- `week-13-multifactor-intro.md`：多因子选股入门
- `reports/cn-etf-rotation-research-sample.md`：A 股 ETF 轮动研究报告样例
- `index.html`：课程静态首页
- `code/quant_course_cli.py`：课程命令行入口

## CLI

```bash
python code/quant_course_cli.py list
python code/quant_course_cli.py run week01
python code/quant_course_cli.py run week07
python code/quant_course_cli.py run paper
python code/quant_course_cli.py run report
```
