# Final Strategy：月度 ETF 动量轮动

这是课程最终项目的骨架，不是实盘交易系统。

## 策略假设

大类资产存在中期动量效应。过去 3 个月表现更强的 ETF，未来 1 个月可能继续表现较强。

## 资产池

- SPY：美股大盘
- QQQ：纳斯达克科技成长
- TLT：长期美债
- GLD：黄金
- VNQ：房地产

## 交易规则

- 每月末计算过去 63 个交易日收益率
- 选择动量最高的 ETF
- 如果最高动量 <= 0，则持有现金
- 信号下一交易日生效

## 运行

```bash
cd /home/ryan/.openclaw/workspace/quant-trading-course
source .venv/bin/activate
python final_strategy/run_daily.py
```

输出会写入：

`final_strategy/logs/daily_signal_log.csv`

## 注意

这个脚本只生成模拟信号，不会下单，不构成投资建议。

## 模拟账户调仓

如果你想让策略维护一个纸面账户，而不仅仅是生成信号：

```bash
python final_strategy/run_paper_rebalance.py
```

它会写入：

- `final_strategy/logs/trade_log.csv`
- `final_strategy/logs/account_log.csv`
- `final_strategy/logs/paper_account_state.json`

注意：这仍然不会真实下单，只是本地模拟账户。

## 生成模拟盘日报

```bash
python final_strategy/generate_report.py
```

输出：

`final_strategy/reports/daily_report.md`
