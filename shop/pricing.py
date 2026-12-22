"""Prices, discounts and totals, in cents."""


def discounted(price: int, percent: int) -> int:
    """`price` less `percent` percent, rounded down."""
    if not 0 <= percent <= 100:
        raise ValueError("percent must be between 0 and 100")
    return price * (100 - percent) // 100


def total(prices: list[int]) -> int:
    return sum(prices)


BULK_QUANTITY = 10  # orders of this many items or more get the bulk discount
BULK_PERCENT = 5


def line_total(unit_price: int, quantity: int) -> int:
    """Price of `quantity` items, with the bulk discount from BULK_QUANTITY items."""
    subtotal = unit_price * quantity
    if quantity >= BULK_QUANTITY:
        return discounted(subtotal, BULK_PERCENT)
    return subtotal
