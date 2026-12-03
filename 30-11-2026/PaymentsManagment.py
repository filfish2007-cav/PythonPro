from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def get_amount(self):
        pass

    @abstractmethod
    def get_description(self):
        pass

    @abstractmethod
    def process(self):
        pass

class BasicPayment(Payment):
    def __init__(self, amount):
        self.amount = amount

    def get_amount(self):
        return self.amount

    def get_description(self):
        return "Basic Payment"

    def process(self):
        print(f"Processing basic payment of {self.amount} UAH")


class PaymentDecorator(Payment):
    def __init__(self, payment):
        self.payment = payment

    def get_amount(self):
        return self.payment.get_amount()

    def get_description(self):
        return self.payment.get_description()

    def process(self):
        return self.payment.process()

class CommissionDecorator(PaymentDecorator):
    def __init__(self, payment):
        super().__init__(payment)
        self.commission_rate = 0.02

    def get_amount(self):
        return self.payment.get_amount() + (self.payment.get_amount() * self.commission_rate)

    def get_description(self):
        return f"{self.payment.get_description()} + Commission"

class TaxDecorator(PaymentDecorator):
    def __init__(self, payment):
        super().__init__(payment)
        self.tax_rate = 0.05

    def get_amount(self):
        return self.payment.get_amount() + (self.payment.get_amount() * self.tax_rate)

    def get_description(self):
        return f"{self.payment.get_description()} + Tax"

class InsuranceDecorator(PaymentDecorator):
    def __init__(self, payment):
        super().__init__(payment)
        self.insurance_fee = 20

    def get_amount(self):
        return self.payment.get_amount() + self.insurance_fee

    def get_description(self):
        return f"{self.payment.get_description()} + Insurance"

class LoggingDecorator(PaymentDecorator):

    def process(self):
        print(f"[LOG] Amount: {self.get_amount()}, Description: {self.get_description()}")

        return self.payment.process()

class NotificationDecorator(PaymentDecorator):

    def process(self):
        print(f"[NOTIFICATION] Payment of {self.get_amount()} UAH processed with description: {self.get_description()}")

        return self.payment.process()




# Order 1: Commission -> Tax -> Insurance -> Logging -> Notification
payment_1 = BasicPayment(1000)
payment_1 = CommissionDecorator(payment_1)
payment_1 = TaxDecorator(payment_1)
payment_1 = InsuranceDecorator(payment_1)
payment_1 = LoggingDecorator(payment_1)
payment_1 = NotificationDecorator(payment_1)

print("Order 1: Percentage fees first, flat insurance last")
payment_1.process()
print(f"Final amount 1: {payment_1.get_amount():.2f} UAH\n")



# Order 2: Insurance -> Commission -> Tax -> Logging -> Notification
payment_2 = BasicPayment(1000)
payment_2 = InsuranceDecorator(payment_2)
payment_2 = CommissionDecorator(payment_2)
payment_2 = TaxDecorator(payment_2)
payment_2 = LoggingDecorator(payment_2)
payment_2 = NotificationDecorator(payment_2)

print("Order 2: Flat insurance first, percentage fees on top")
payment_2.process()
print(f"Final amount 2: {payment_2.get_amount():.2f} UAH")

