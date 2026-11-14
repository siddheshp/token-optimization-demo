import pytest

from shop.pricing import MAX_DISCOUNT_PCT, apply_discount, add_tax, final_price


def test_no_discount_returns_price():
    assert apply_discount(100.0, 0) == 100.0


def test_simple_discount():
    assert apply_discount(100.0, 25) == 75.0


def test_discount_is_capped():
    # Business rule: discounts never exceed MAX_DISCOUNT_PCT (50%).
    # An 80% discount must be treated as a 50% discount.
    assert apply_discount(100.0, 80) == 50.0
    assert apply_discount(40.0, 100) == 20.0
    assert MAX_DISCOUNT_PCT == 50.0


def test_negative_discount_rejected():
    with pytest.raises(ValueError):
        apply_discount(100.0, -5)


def test_negative_price_rejected():
    with pytest.raises(ValueError):
        apply_discount(-1.0, 10)


def test_add_tax():
    assert add_tax(100.0) == 108.0


def test_final_price_combines_discount_and_tax():
    # 100 -> 25% off = 75 -> +8% tax = 81.00
    assert final_price(100.0, 25) == 81.0
