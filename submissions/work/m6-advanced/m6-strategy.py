class NoDiscount:
    def apply(self, amount):
        return amount

class PercentOff:
    def __init__(self, percent):
        self.percent = percent

    def apply(self, amount):
        return amount * (1 - self.percent / 100)

class FlatOff:
    def __init__(self, discount):
        self.discount = discount

    def apply(self, amount):
        return max(0, amount - self.discount)

class Checkout:
    def __init__(self, strategy):
        self.strategy = strategy

    def total(self, prices):
        subtotal = sum(prices)
        return self.strategy.apply(subtotal)

cart = [200, 300, 100]
checkout = Checkout(NoDiscount())
print(checkout.total(cart))
checkout.strategy = PercentOff(10)
print(checkout.total(cart))
checkout.strategy = FlatOff(50)
print(checkout.total(cart))
print(Checkout(FlatOff(1000)).total(cart))
