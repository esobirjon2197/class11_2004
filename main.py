# 11-m
class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def check_balance(self):
        if self.balance == 0:
            print("Hisob bo'sh")
        else:
            print("Balans: 1000$")

b1 = BankAccount(0)

b1.check_balance()
