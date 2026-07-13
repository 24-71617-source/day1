# ENCAPSULATION

class BankAccount:
    def __init__(self, balance):
        self.__balance = balance # Private attribute
    def deposit(self, amount):
        self.__balance += amount
    def get_balance(self):
        return self.__balance
    
payroll= BankAccount(1000)
payroll.deposit(1000)

# to acces the private attribute (self.__balance)
print(payroll.get_balance())
