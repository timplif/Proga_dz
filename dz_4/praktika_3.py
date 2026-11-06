class Product:
    def __init__(self, name, price, stock, category):
        self.name = name
        self.price = price
        self.stock = stock
        self.category = category


class ShoppingCart:
    def __init__(self):
        self.items = {}

    def add_product(self, product, quantity=1):
        if product.name in self.items:
            self.items[product.name][1] += quantity
        else:
            self.items[product.name] = [product, quantity]
        print(f"В корзину добавлено: {product.name} x{quantity}")

    def remove_product(self, product):
        if product.name in self.items:
            del self.items[product.name]
            print(f"{product.name} удалён из корзины")

    def update_quantity(self, product, quantity):
        if product.name in self.items:
            self.items[product.name][1] = quantity
            print(f"Количество {product.name} изменено на {quantity}")

    def total_price(self):
        return sum(product.price * qty for product, qty in self.items.values())


class Order:
    TAX = 0.10
    DISCOUNT = 0.05

    def __init__(self, customer, cart):
        self.customer = customer
        self.cart = cart
        self.total = self.calculate_total()

    def calculate_total(self):
        total = self.cart.total_price()
        total -= total * self.DISCOUNT
        total += total * self.TAX
        return total


class Customer:
    def __init__(self, name, email):
        self.name = name
        self.email = email
        self.order_history = []

    def make_order(self, cart):
        order = Order(self, cart)
        self.order_history.append(order)
        print(f"Заказ оформлен на {self.name}! Итого: {order.total:.2f} руб.")
        return order


phone = Product("Смартфон", 30000, 5, "Электроника")
case = Product("Чехол", 1500, 20, "Аксессуары")

customer = Customer("Иван", "ivan@mail.ru")

cart = ShoppingCart()
cart.add_product(phone)
cart.add_product(case, 2)
cart.update_quantity(case, 1)

print(f"Сумма корзины без скидок и налогов: {cart.total_price()} руб.")

order = customer.make_order(cart)
print(f"Заказов в истории: {len(customer.order_history)}")
