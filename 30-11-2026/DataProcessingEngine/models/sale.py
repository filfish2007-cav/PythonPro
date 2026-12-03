class Sale:
    total_attempts = 0
    successful_sales = 0
    VALID_STATUSES = {"completed", "pending", "cancelled","refunded"}

    def __init__(self, id, product, category, quantity, price, status):
        Sale.total_attempts += 1

        if not all([id, product, category, quantity, price, status]):
            raise ValueError("Missing fields")

        try:
            self.id = int(id)
            self.quantity = int(quantity)
            self.price = float(price)
        except (ValueError, TypeError):
            raise ValueError("Invalid numeric types")

        if self.quantity <= 0 or self.price <= 0:
            raise ValueError("Quantity and price must be greater than 0")

        if status not in self.VALID_STATUSES:
            raise ValueError("Invalid status")

        self.product = str(product).strip()
        self.category = str(category).strip()
        self.status = status

        Sale.successful_sales += 1