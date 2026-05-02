# Week 11 Lab：模拟盘账户

## 目标

维护一个不会真实下单的纸面账户。

## 任务

1. 读取最新策略信号。
2. 读取当前模拟账户状态。
3. 按目标仓位调仓。
4. 扣手续费。
5. 写交易日志。
6. 写账户日志。

## 验收

运行：

```bash
python final_strategy/run_paper_rebalance.py
```

应生成：

- trade_log.csv
- account_log.csv
- paper_account_state.json
