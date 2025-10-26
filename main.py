from models.stock import Stock
from models.portfolio import Portfolio

def main():
    # Definimos las acciones con precios simulados
    stocks = {
        "AAPL": Stock("AAPL", 175.0),
        "META": Stock("META", 300.0)
    }

    # Valores invertidos actualmente
    holdings = {
        "AAPL": 5000.0,
        "META": 3000.0
    }

    # Distribución objetivo del portafolio
    target_allocation = {
        "AAPL": 0.6,
        "META": 0.4
    }

    portfolio = Portfolio(holdings, target_allocation, stocks)

    print("Current weights before of rebalance:")
    for symbol, weight in portfolio.current_weights().items():
        print(f"  {symbol}: {weight:.2%}")

    portfolio.rebalance()

if __name__ == "__main__":
    main()
