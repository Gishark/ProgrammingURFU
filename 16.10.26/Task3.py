class Product:
    def __init__(self, name, price, stock, category):
        self.name = name
        self.price = price
        self.stock = stock
        self.category = category


class ShoppingCart:
    def __init__(self):
        self.products = {}

    def add(self, product, quantity):
        self.update(product, self.products.get(product, 0) + quantity)

    def remove(self, product):
        self.products.pop(product, None)

    def update(self, product, quantity):
        if quantity == 0:
            self.remove(product)
        elif 0 < quantity <= product.stock:
            self.products[product] = quantity
        else:
            print("Недопустимое количество")


class Order:
    def __init__(self, cart, discount=0, tax=0):
        self.products = cart.products.copy()
        self.discount = discount
        self.tax = tax

    def total(self):
        price = sum(p.price * q for p, q in self.products.items())
        return round(price * (1 - self.discount / 100) * (1 + self.tax / 100), 2)

    def buy(self):
        for product, quantity in self.products.items():
            if quantity > product.stock:
                return False
        for product, quantity in self.products.items():
            product.stock -= quantity
        return True


class Customer:
    def __init__(self, name):
        self.name = name
        self.orders = []

    def make_order(self, cart, discount=0, tax=0):
        order = Order(cart, discount, tax)
        if cart.products and order.buy():
            self.orders.append(order)
            cart.products.clear()
            print("Цена заказа:", order.total())
        else:
            print("Невозможно оформить заказ")


product = Product("Клавиатура", 2000, 10, "Электроника")
customer = Customer("Иван")
cart = ShoppingCart()

cart.add(product, 2)
cart.update(product, 3)
customer.make_order(cart, 10, 5)
print("Остаток:", product.stock)
print("Заказов:", len(customer.orders))
