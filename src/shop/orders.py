"""Order totals built on top of pricing rules."""

from dataclasses import dataclass, field

from shop.pricing import apply_discount, add_tax


@dataclass
class LineItem:
    sku: str
    unit_price: float
    quantity: int = 1

    @property
    def subtotal(self) -> float:
        return round(self.unit_price * self.quantity, 2)


@dataclass
class Order:
    items: list[LineItem] = field(default_factory=list)
    discount_pct: float = 0.0

    def add(self, sku: str, unit_price: float, quantity: int = 1) -> None:
        self.items.append(LineItem(sku, unit_price, quantity))

    @property
    def subtotal(self) -> float:
        return round(sum(i.subtotal for i in self.items), 2)

    def total(self) -> float:
        """Order total: discount applied to the subtotal, then tax."""
        return add_tax(apply_discount(self.subtotal, self.discount_pct))
