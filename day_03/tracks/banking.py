# Track: Personal Banking System
# Build every part in this one file.

# BankAccount
# TODO: BankAccount(account_number, owner, balance=0) stores all three values
# TODO: deposit(amount) adds to balance
# TODO: withdraw(amount) takes from balance
# TODO: rename(new_owner) raises ValueError for a blank owner, then saves the stripped owner
# TODO: __str__ returns "A001 Ana Reyes (PHP 5,000)"



class BankAccount():
    def __init__(self,account_name, owner, balance):
        self.account_name = account_name
        self.owner = owner
        self.balance = balance

    def deposit(self,balance):
        self.balance += balance

    def withdraw(self,balance):
        self.balance -= balance

    def rename(self,new_name):
        if not new_name.strip():
            raise ValueError("Name cannot be empty")

        self.name = new_name.strip()

    def __str__(self):
        return f"{self.account_name} {self.owner} {self.balance}"



ana = BankAccount ("A001","Ana Reyes", 5000)  # TODO: BankAccount("A001", "Ana Reyes", 5000)
ben = BankAccount ("A002","Herna Botin", 50000)  # TODO: BankAccount("A002", "Ben Cruz", 1200)

ana.withdraw(1000)
ana.deposit(500)
ana.rename("Ana R. Reyes")

print(ana)
print(ben)
