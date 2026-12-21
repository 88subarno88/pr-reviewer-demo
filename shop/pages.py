"""Split a list into pages for API responses."""


def page(items: list, number: int, size: int = 20) -> list:
    """Items on page `number`, counting pages from 1."""
    start = (number - 1) * size
    return items[start : start + size]
