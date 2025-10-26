from dataclasses import dataclass

@dataclass
class Stock:
    """
    Represent an individual action whithin the portfolio.

    Representa una acción individual dentro del portafolio.
    """

    symbol: str
    price: float

    def update_price(self, new_price: float) -> None:
        """
        Update the current price of stock.

        Actualiza el precio actual de la acción.

        Args:
            new_price (float): New market price.
        """
        self.price = new_price

    def current_price(self) -> float:
        """
        Return the current price of stock.

        Retorna el precio actual de la acción.

        Returns:
            float: Current price.
        """
        return self.price
