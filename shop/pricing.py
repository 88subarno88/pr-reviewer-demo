"""Prices, discounts and totals, in cents."""


def discounted(price: int, percent: int) -> int:
    """`price` less `percent` percent, rounded down."""
    if not 0 <= percent <= 100:
        raise ValueError("percent must be between 0 and 100")
    return price * (100 - percent) // 100


def total(prices: list[int]) -> int:
    return sum(prices)


def average(prices: list[int]) -> int | None:
    """The mean price, rounded down; None for no prices."""
    if not prices:
        return None
    return sum(prices) // len(prices)
