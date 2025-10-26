from models.stock import Stock
from models.portfolio import Portfolio

def test_rebalance_basic():
    stocks = {"AAPL": Stock("AAPL", 175), "META": Stock("META", 300)}
    holdings = {"AAPL": 5000, "META": 3000}
    targets = {"AAPL": 0.6, "META": 0.4}

    portfolio = Portfolio(holdings, targets, stocks)
    result = portfolio.rebalance()

    assert result["SELL"]["AAPL"] == 200
    assert result["BUY"]["META"] == 200
