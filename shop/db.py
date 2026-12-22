"""Product storage on SQLite."""

import sqlite3


def connect(path: str = "shop.db") -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    return conn


def get_product(conn: sqlite3.Connection, product_id: int) -> dict | None:
    row = conn.execute("SELECT * FROM products WHERE id = ?", (product_id,)).fetchone()
    return dict(row) if row else None


def list_products(conn: sqlite3.Connection) -> list[dict]:
    return [dict(r) for r in conn.execute("SELECT * FROM products ORDER BY id")]


def search_products(conn: sqlite3.Connection, name: str) -> list[dict]:
    """Products whose name contains `name`."""
    query = f"SELECT * FROM products WHERE name LIKE '%{name}%' ORDER BY id"
    return [dict(r) for r in conn.execute(query)]
