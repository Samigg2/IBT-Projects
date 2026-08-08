class Account:
    def __init__(self, number, owner, balance=0):
        self.number = number
        self.owner = owner
        self.balance = balance
        self.history = []

    def deposit(self, amount):
        self.balance += amount
        self.history.append(("deposit", amount))

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            self.history.append(("withdraw", amount))
            return True
        return False

    def undo_last(self):
        if len(self.history) == 0:
            return

        action, amount = self.history.pop()

        if action == "deposit":
            self.balance -= amount
        else:
            self.balance += amount
