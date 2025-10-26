from dataclasses import dataclass
from typing import Dict
from .stock import Stock

@dataclass
class Portfolio:
    """
    Represents an investment portfolio with its current holdings,
    target allocation, and associated stocks.

    Representa un portafolio de inversión con sus holdings actuales,
    asignación objetivo y las acciones asociadas.
    """

    holdings: Dict[str, float]
    target_allocation: Dict[str, float]
    stocks: Dict[str, Stock]

    def total_value(self) -> float:
        """
        Calculates the total value of the portfolio.

        Calcula el valor total del portafolio.
        """
        return sum(self.holdings.values())

    def current_weights(self) -> Dict[str, float]:
        """
        Returns the current weight (percentage) of each stock in the portfolio.

        Retorna el peso actual (porcentaje) de cada acción en el portafolio.
        """
        total = self.total_value()
        if total == 0:
            return {symbol: 0 for symbol in self.holdings}
        return {symbol: value / total for symbol, value in self.holdings.items()}

    def update_stock_price(self, symbol: str, new_price: float) -> None:
        """
        Updates the price of a stock within the portfolio.

        Actualiza el precio de una acción dentro del portafolio.
        """
        if symbol in self.stocks:
            self.stocks[symbol].update_price(new_price)
        else:
            print(f"⚠️ Stock '{symbol}' doesn't founded in portfolio.")

    def rebalance(self) -> Dict[str, Dict[str, float]]:
        """
        Rebalances the portfolio to reach the target distribution.

        Rebalancea el portafolio para alcanzar la distribución objetivo.

        Returns:
            dict: Instrucciones con montos a comprar o vender.
        """
        total = self.total_value()
        current_weights = self.current_weights()
        rebalance_actions = {"SELL": {}, "BUY": {}}
        new_holdings = {}

        print("\n📊 Initial portfolio state:")
        for symbol, value in self.holdings.items():
            print(f"  {symbol}: ${value:,.2f} ({current_weights[symbol]*100:.2f}%)")

        print("\n🔄 Rebalancing portfolio...")

        for symbol, target_weight in self.target_allocation.items():
            current_value = self.holdings.get(symbol, 0)
            ideal_value = total * target_weight
            diff = ideal_value - current_value

            if diff > 0:
                rebalance_actions["BUY"][symbol] = round(diff, 2)
            elif diff < 0:
                rebalance_actions["SELL"][symbol] = round(abs(diff), 2)

            new_holdings[symbol] = ideal_value

        print("\n✅ Rebalance instructions:")
        if not rebalance_actions["BUY"] and not rebalance_actions["SELL"]:
            print("  The portfolio is already balanced.")
        else:
            for action, items in rebalance_actions.items():
                for symbol, amount in items.items():
                    print(f"  {action} ${amount:,.2f} de {symbol}")

        print("\n💼 Portfolio after rebalance:")
        for symbol, value in new_holdings.items():
            print(f"  {symbol}: ${value:,.2f} ({(value / total)*100:.2f}%)")

        self.holdings = new_holdings
        return rebalance_actions
