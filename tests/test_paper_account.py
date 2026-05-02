import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))

from paper_account import PaperAccount


def test_paper_account_buy():
    acct = PaperAccount(cash=1000, fee_rate=0.001)
    trades = acct.rebalance_to_single_asset("2020-01-01", "SPY", 1.0, {"SPY": 100})
    assert trades
    assert acct.positions["SPY"] > 0
    assert acct.cash >= 0


def test_paper_account_cash():
    acct = PaperAccount(cash=1000, positions={"SPY": 5}, fee_rate=0.001)
    trades = acct.rebalance_to_single_asset("2020-01-02", "CASH", 0.0, {"SPY": 100})
    assert trades
    assert acct.positions["SPY"] == 0
    assert acct.cash > 1000
