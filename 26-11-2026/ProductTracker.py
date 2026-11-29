class Product:
    ALLOWED_CATEGORIES = ("Electronics", "Clothing", "Food", "Books")

    def __init__(self, name, price, quantity, category):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.category = category

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Name cannot be empty.")
        self._name = value.strip()

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)) or value < 0:
            raise ValueError("Price cannot be negative.")
        self._price = value

    @property
    def quantity(self):
        return self._quantity

    @quantity.setter
    def quantity(self, value):
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            raise ValueError("Quantity cannot be negative.")
        self._quantity = value

    @property
    def category(self):
        return self._category

    @category.setter
    def category(self, value):
        if value not in self.ALLOWED_CATEGORIES:
            raise ValueError("Invalid category.")
        self._category = value

    def increase_stock(self, amount):
        if isinstance(amount, bool) or not isinstance(amount, int) or amount <= 0:
            raise ValueError("Amount must be positive.")
        self.quantity += amount

    def decrease_stock(self, amount):
        if isinstance(amount, bool) or not isinstance(amount, int) or amount <= 0:
            raise ValueError("Amount must be positive.")
        if amount > self.quantity:
            raise ValueError("Not enough stock.")
        self.quantity -= amount

    def calculate_total_value(self):
        return self.price * self.quantity

    def __str__(self):
        return f"Product(name={self.name}, price={self.price}, quantity={self.quantity}, category={self.category})"

    def __eq__(self, other):
        if isinstance(other, Product):
            return self.name == other.name and self.category == other.category
        return False

    def __lt__(self, other):
        if isinstance(other, Product):
            return self.price < other.price
        return NotImplemented

    def __add__(self, other):
        if not isinstance(other, Product) or self != other:
            raise ValueError("Can only add compatible products.")
        self.quantity += other.quantity
        return self

    def __mul__(self, number):
        if isinstance(number, bool) or not isinstance(number, int) or number < 0:
            raise ValueError("Multiplier must be a non-negative integer.")
        self.quantity *= number
        return self


## tests:
# product1 = Product("Keyboard", 1500, 10, "Electronics")
# product2 = Product("Keyboard", 1500, 5, "Electronics")
# product3 = Product("Mouse", 800, 20, "Electronics")
#
# print(product1)
# print(product3)
#
# product1.increase_stock(5)
# print(product1.quantity)
#
# product1.decrease_stock(3)
# print(product1.quantity)
#
# print(product1.calculate_total_value())
#
# print(product1 == product2)
# print(product1 == product3)
# print(product3 < product1)
#
# product1 + product2
# print(product1)
#
# product1 * 2
# print(product1)
#
# try:
#     bad_name = Product("", 100, 1, "Electronics")
# except ValueError as e:
#     print(e)
#
# try:
#     product1.price = -500
# except ValueError as e:
#     print(e)
#
# try:
#     product1.quantity = -2
# except ValueError as e:
#     print(e)
#
# try:
#     product1.category = "Furniture"
# except ValueError as e:
#     print(e)
#
# try:
#     product1.decrease_stock(1000)
# except ValueError as e:
#     print(e)
#
# try:
#     product1 + product3
# except ValueError as e:
#     print(e)
#
# try:
#     product1 * -2
# except ValueError as e:
#     print(e)