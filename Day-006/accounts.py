class Account:
    def __init__(self, number, owner, balance=0):
        self.number = number
        self.owner = owner
        self.balance = balance
        self.observers = []

    def deposit(self, amount):
        self.balance += amount
        self.notify("deposit", amount)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            self.notify("withdraw", amount)
            return True
        return False

    def subscribe(self, observer):
        self.observers.append(observer)

    def notify(self, action, amount):
        for observer in self.observers:
            observer.update(self, action, amount)


class SavingsAccount(Account):
    pass


class CheckingAccount(Account):
    pass


class SMSAlert:
    def update(self, account, action, amount):
        print("SMS:", action, amount, "on account", account.number)


class AccountFactory:
    @staticmethod
    def create(kind, number, owner, balance=0):
        if kind == "savings":
            return SavingsAccount(number, owner, balance)
        elif kind == "checking":
            return CheckingAccount(number, owner, balance)
        else:
            return Account(number, owner, balance)


# Simple test
account = AccountFactory.create("savings", "1001", "Samuel", 1000)

alert = SMSAlert()
account.subscribe(alert)

account.deposit(500)
account.withdraw(200)

print("Balance:", account.balance)
