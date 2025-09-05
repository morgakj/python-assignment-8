"""
TASK: Create a BankAccount class.

Requirements:
1. Each account should have an owner name and a starting balance.
2. Provide a method to deposit money.
3. Provide a method to withdraw money (only if sufficient balance).
4. Provide a method to check current balance.

Example Usage:
    acc = BankAccount("Alice", 1000)
    acc.deposit(500)
    acc.withdraw(200)
    print(acc.get_balance())  # 1300
"""
class BankAccount:
    def __init__(self, AcountName,balance=0):
        self.AcountName = AcountName
        self.balance = balance
        
    def deposit(self, amount):
        self.balance += amount
        return self.balance

    def withdraw(self,amount):
        if  amount > self.balance:
            return "insuficient balance"
        else:
            self.balance -= amount
            return self.balance
    def current_balance(self):
        return self.balance
acc =BankAccount("yusuf",1000)
print(acc.deposit(500))
print(acc.withdraw(200))
print (acc.current_balance())
