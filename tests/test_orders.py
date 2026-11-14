from shop.orders import Order


def test_empty_order_total_is_zero():
    assert Order().total() == 0.0


def test_order_subtotal():
    o = Order()
    o.add("WIDGET", 10.0, 3)
    o.add("GADGET", 5.5, 2)
    assert o.subtotal == 41.0


def test_order_total_with_discount_and_tax():
    o = Order(discount_pct=25)
    o.add("WIDGET", 100.0, 1)
    # 100 -> 75 -> 81.00
    assert o.total() == 81.0
