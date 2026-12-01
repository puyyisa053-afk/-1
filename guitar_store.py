from dataclasses import dataclass


@dataclass
class Guitar:
    sku: str
    name: str
    price: float
    stock: int


class GuitarStore:
    def __init__(self, inventory: list[Guitar]):
        self.inventory = {item.sku: item for item in inventory}

    def show_catalog(self) -> None:
        print("=== รายการกีตาร์ในร้าน ===")
        for item in self.inventory.values():
            print(f"[{item.sku}] {item.name} | ราคา {item.price:,.0f} บาท | คงเหลือ {item.stock} ตัว")

    def checkout(self, orders: list[tuple[str, int]], discount_percent: float = 0.0) -> float:
        subtotal = 0.0
        for sku, qty in orders:
            guitar = self.inventory.get(sku)
            if not guitar:
                raise ValueError(f"ไม่พบรหัสสินค้า {sku}")
            if qty <= 0 or guitar.stock < qty:
                raise ValueError(f"สต็อกไม่พอสำหรับ {guitar.name} (เหลือ {guitar.stock} ตัว)")
            guitar.stock -= qty
            subtotal += guitar.price * qty

        discount_amount = subtotal * (discount_percent / 100.0)
        net_total = subtotal - discount_amount
        return net_total


if __name__ == "__main__":
    store = GuitarStore([
        Guitar("GTR-01", "Gibson Les Paul Studio", 54000, 3),
        Guitar("GTR-02", "Taylor GS Mini", 21500, 5),
    ])
    store.show_catalog()
    total = store.checkout([("GTR-01", 1), ("GTR-02", 1)], discount_percent=5)
    print(f"\nยอดสุทธิหลังหักส่วนลด 5%: {total:,.2f} บาท")
    store.show_catalog()