class CashPayment:
    def __init__(self, amount):
        self.amount = amount

    def total(self):
        return self.amount


class OnlinePayment:
    def __init__(self, amount, fee):
        # TODO: Store amount and fee
        self.amount = amount
        self.fee = fee

    def total(self):
        # TODO: Return amount + fee
        self.amount = self.fee + self.amount
        return self.amount


class DiscountedPayment:
    def __init__(self, amount, discount):
        # TODO: Store amount and discount
        self.amount = amount
        self.discount = discount

    def total(self):
        # TODO: Return amount - discount
        self.amount =  self.amount - self.discount
        return self.amount


payments = [
    CashPayment(1_000),
    OnlinePayment(1_000, 25),
    DiscountedPayment(1_000, 150),
]

for payment in payments:
    print(payment.total())
