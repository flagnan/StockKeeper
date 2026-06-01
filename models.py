import uuid


class Item:
    def __init__(self, name: str, quantity: int, price: float,
                 item_id: str = None):
        self.item_id = item_id or str(uuid.uuid4())
        self.name = name
        self.quantity = int(quantity)
        self.price = float(price)

    def to_dict(self) -> dict:
        return {
            "item_id": self.item_id,
            "name": self.name,
            "quantity": self.quantity,
            "price": self.price
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            name=data["name"],
            quantity=data["quantity"],
            price=data["price"],
            item_id=data.get("item_id")
        )
