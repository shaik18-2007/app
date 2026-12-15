class CreditCard:
    def pay(self, amount):
        print(f"paying ${amount} using Credit Card.")
class Paypal:
    def pay(self, amount):
        print(f"paying ${amount} using paypal.")
class ShoppingCart:
    def __init__(self, payment_strategy):
        self.payment_strategy= payment_strategy 
    def checkout(self, amount):
        self.payment_strategy.pay(amount)

cart=ShoppingCart(Paypal())  
cart.checkout(200)

cart=ShoppingCart(CreditCard())
cart.checkout(200) 