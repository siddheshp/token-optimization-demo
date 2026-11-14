"""Pricing rules: discounts and tax.

Business rules (see tests/test_pricing.py):
- Discounts are percentages in [0, 100].
- Negative discounts are rejected.
- Discounts are CAPPED at MAX_DISCOUNT_PCT — no order may be discounted more.
- All money values are rounded to 2 decimals.
"""

MAX_DISCOUNT_PCT = 50.0
TAX_RATE = 0.08


def apply_discount(price: float, discount_pct: float) -> float:
    """Return *price* after applying a percentage discount.

    Raises ValueError for negative prices or discounts.
    Discounts above MAX_DISCOUNT_PCT must be capped at MAX_DISCOUNT_PCT.
    """
    if price < 0:
        raise ValueError("price must be >= 0")
    if discount_pct < 0:
        raise ValueError("discount_pct must be >= 0")
    # NOTE: intentionally missing the MAX_DISCOUNT_PCT cap — this is the
    # planted bug that makes test_discount_is_capped fail during the demos.
    return round(price * (1 - discount_pct / 100), 2)


def add_tax(price: float) -> float:
    """Return *price* with sales tax added."""
    if price < 0:
        raise ValueError("price must be >= 0")
    return round(price * (1 + TAX_RATE), 2)


def final_price(price: float, discount_pct: float = 0.0) -> float:
    """Discounted price with tax applied."""
    return add_tax(apply_discount(price, discount_pct))
