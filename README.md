# quant-trading

A beginner-friendly quantitative trading course and runnable project.

It includes:

- 12-week course notes
- Jupyter notebooks
- labs and sample solutions
- performance metrics and backtesting helpers
- ETF rotation demos for US and China ETF examples
- a paper-trading account simulator
- a lightweight web UI served by Docker/Nginx

> Educational use only. Nothing here is investment advice.

## Web UI

Run with Docker:

```bash
docker run --rm -p 8080:80 ryantj/quant-trading:latest
```

Open:

```text
http://localhost:8080
```

Or with GHCR:

```bash
docker run --rm -p 8080:80 ghcr.io/flywindw666/quant-trading:latest
```

## Local Python course environment

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Run demos:

```bash
python code/quant_course_cli.py list
python code/quant_course_cli.py run week01
python code/quant_course_cli.py run week07
python code/quant_course_cli.py run paper
python code/quant_course_cli.py run report
```

Run tests:

```bash
python -m pytest tests -q
```

## Course entry points

- [`COURSE.md`](COURSE.md) — course navigation
- [`learning-dashboard.md`](learning-dashboard.md) — progress tracker
- [`project-template.md`](project-template.md) — strategy research template
- [`docs/backtest-checklist.md`](docs/backtest-checklist.md) — backtest checklist
- [`docs/live-trading-checklist.md`](docs/live-trading-checklist.md) — pre-live checklist

## Docker build

```bash
docker build -t quant-trading:latest .
```

## Images

- Docker Hub: `ryantj/quant-trading:latest`
- GHCR: `ghcr.io/flywindw666/quant-trading:latest`

## License

MIT
# 量化交易入门学习资料包

对象：仅懂基础金融知识、希望系统入门量化交易的人。

目标：12 周后，你应该能够独立完成一个低频量化策略的完整流程：

1. 获取并清洗金融数据
2. 计算收益和风险指标
3. 编写最小回测框架
4. 实现趋势、均值回归、ETF 轮动等基础策略
5. 评估过拟合和样本外表现
6. 加入风控和仓位管理
7. 运行模拟盘并生成交易日志

> 注意：本资料仅用于学习研究，不构成投资建议。量化交易的第一课不是赚钱，而是知道自己在哪里可能亏钱。

## 学习节奏

建议每周投入 5–10 小时：

- 2 小时：读本周资料
- 2–4 小时：写代码和做练习
- 1–2 小时：复盘结果
- 1–2 小时：阅读延伸资料

## 文件结构

- `week-01-python-data.md`：Python 与金融数据处理
- `week-02-risk-metrics.md`：收益、波动、回撤、夏普
- `week-03-statistics.md`：统计基础与信号验证
- `week-04-backtesting.md`：手写最小回测框架
- `week-05-trend-following.md`：趋势跟踪策略
- `week-06-mean-reversion.md`：均值回归策略
- `week-07-etf-rotation.md`：ETF 轮动策略
- `week-08-overfitting.md`：过拟合与样本外检验
- `week-09-risk-management.md`：风控与仓位管理
- `week-10-data-engineering.md`：数据源与工程化
- `week-11-paper-trading.md`：模拟盘系统
- `week-12-final-project.md`：最终项目与实盘前检查
- `glossary.md`：核心术语表
- `project-template.md`：策略研究文档模板

## 推荐学习路径

不要跳着学。量化学习最怕“策略焦虑”：总想找更复杂的公式，结果连数据是否可用、回测是否作弊都没搞清楚。

推荐顺序：

Python 数据处理 → 风险指标 → 统计检验 → 手写回测 → 简单策略 → 风控 → 模拟盘。

## 最小环境

建议安装：

```bash
python -m venv .venv
source .venv/bin/activate
pip install pandas numpy matplotlib yfinance akshare scipy statsmodels jupyter
```

如果你主要研究 A 股，可以重点看 `akshare` / `tushare`。如果先学习美股/ETF，用 `yfinance` 更省事。

## 已升级内容

本课程包现在包含可运行代码和最终项目骨架：

- `code/data.py`：数据下载、缓存、价格矩阵
- `code/performance.py`：绩效指标
- `code/backtest.py`：双均线、布林带策略
- `code/rotation.py`：ETF 轮动仓位与组合收益
- `code/risk.py`：波动率目标、最大回撤停机示例
- `code/week07_etf_rotation_demo.py`：ETF 轮动完整 demo
- `code/week09_rotation_with_risk_demo.py`：带风控的 ETF 轮动 demo
- `labs/`：练习任务
- `learning-dashboard.md`：学习进度看板
- `final_strategy/`：最终项目骨架，可每日生成模拟信号

建议先跑：

```bash
python code/week01_starter.py
python code/week04_ma_backtest_demo.py
python code/week07_etf_rotation_demo.py
python final_strategy/run_daily.py
```

## Notebook 讲义

新增 `notebooks/`，包含 12 周 Jupyter Notebook：

```bash
jupyter notebook notebooks
```

每个 notebook 都可以直接运行，并和 `code/` 下的工具函数配合使用。

## A 股补充

新增 A 股/中国 ETF 支持：

- `code/ashare_data.py`：AkShare 数据适配
- `code/week07_cn_etf_rotation_demo.py`：A 股 ETF 轮动 demo
- `a-share/README.md`：A 股量化学习说明
- `docs/a-share-data-guide.md`：A 股数据源指南

运行示例：

```bash
python code/week07_cn_etf_rotation_demo.py
```

注意：AkShare 接口可能变化。如果脚本报接口错误，先看 `docs/a-share-data-guide.md`。

## 研究与实盘检查文档

新增：

- `COURSE.md`：课程总导航，像电子书目录一样使用
- `docs/research-method.md`：量化策略研究方法
- `docs/backtest-checklist.md`：回测检查清单
- `docs/live-trading-checklist.md`：实盘前检查清单
- `reports/etf-rotation-research-sample.md`：ETF 轮动研究报告样例
- `solutions/week-01-solution.py`、`solutions/week-04-solution.py`：示例解法
- `code/paper_account.py`：模拟账户
- `final_strategy/run_paper_rebalance.py`：模拟账户调仓脚本

## 新增完整 labs / solutions / 日报

已补齐：

- `labs/week-02-lab.md` 到 `labs/week-12-lab.md`
- `solutions/week-02-solution.py` 到 `solutions/week-11-solution.py`
- `solutions/week-12-solution.md`
- `code/daily_report.py`
- `final_strategy/generate_report.py`

模拟盘日报：

```bash
python final_strategy/generate_report.py
```

## 高级升级

新增：

- `index.html`：静态课程首页
- `code/quant_course_cli.py`：课程 CLI
- `tests/`：核心函数单元测试
- `week-13-multifactor-intro.md`：多因子选股入门 bonus
- `reports/cn-etf-rotation-research-sample.md`：A 股 ETF 轮动报告样例

运行 CLI：

```bash
python code/quant_course_cli.py list
python code/quant_course_cli.py run week07
```

运行测试：

```bash
python -m pytest tests
```
