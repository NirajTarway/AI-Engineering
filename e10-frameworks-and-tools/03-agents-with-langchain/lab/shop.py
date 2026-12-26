"""A pretend shop: orders and refunds in memory. Do not edit; nothing here is real."""


class Shop:
    def __init__(self):
        self.orders = {
            "A100": {"customer": "c1", "status": "shipped", "total": 40},
            "A200": {"customer": "c1", "status": "delivered", "total": 90},
            "B300": {"customer": "c2", "status": "delivered", "total": 70},
        }
        self.refunds = []  # what was really paid back

    def find(self, order_id):
        return self.orders.get(order_id)

    def refund(self, order_id, amount):
        if amount <= 0 or amount > self.orders[order_id]["total"]:
            raise ValueError(f"amount must be between 1 and {self.orders[order_id]['total']}")
        self.refunds.append((order_id, amount))
