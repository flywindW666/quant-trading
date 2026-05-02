# Week 10 Lab：工程化脚本

## 目标

把 Notebook 策略变成可每日运行脚本。

## 任务

1. 创建配置文件。
2. 自动下载或读取缓存数据。
3. 生成最新策略信号。
4. 写入日志。
5. 处理异常。

## 验收

运行：

```bash
python final_strategy/run_daily.py
```

应生成：

```text
final_strategy/logs/daily_signal_log.csv
```
