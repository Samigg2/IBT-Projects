
class Account:

    def __init__(self, account_number, account_holder, balance):
        self.account_number = account_number
        self.account_holder = account_holder
        self.__balance = balance
        self.history = []

    def deposit(self, amount):
        self.__balance += amount
        self.history.append("Deposit " + str(amount))
        print("Deposit successful.")

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            self.history.append("Withdraw " + str(amount))
            print("Withdrawal successful.")
        else:
            print("Insufficient balance.")

    def undo_last(self):
        if len(self.history) > 0:
            last = self.history.pop()
            print("Removed:", last)
        else:
            print("No transaction to undo.")

    def get_balance(self):
        return self.__balance

    def add_balance(self, amount):
        self.__balance += amount

    def statement(self):
        print("Account Holder :", self.account_holder)
        print("Account Number :", self.account_number)
        print("Balance        :", self.get_balance(), "ETB")
        print("History        :", self.history)


class SavingsAccount(Account):

    def __init__(self, account_number, account_holder, balance, interest_rate):
        super().__init__(account_number, account_holder, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.get_balance() * self.interest_rate
        self.add_balance(interest)
        self.history.append("Interest " + str(interest))
        print("Interest added.")

    def statement(self):
        print("Savings Account")
        super().statement()


class CurrentAccount(Account):

    def __init__(self, account_number, account_holder, balance, overdraft):
        super().__init__(account_number, account_holder, balance)
        self.overdraft = overdraft

    def withdraw(self, amount):
        if amount <= self.get_balance() + self.overdraft:
            self.add_balance(-amount)
            self.history.append("Withdraw " + str(amount))
            print("Withdrawal successful.")
        else:
            print("Overdraft limit exceeded.")

    def statement(self):
        print("Current Account")
        super().statement()


class AccountRegistry:

    def __init__(self):
        self.accounts = {}

    def add(self, account):
        self.accounts[account.account_number] = account

    def find(self, account_number):
        if account_number in self.accounts:
            return self.accounts[account_number]
        else:
            return None

    def list_all(self):
        for account in self.accounts.values():
            account.statement()
            print()


# ---------------- MAIN PROGRAM ----------------

registry = AccountRegistry()

savings = SavingsAccount("1001", "Samuel", 5000, 0.05)
current = CurrentAccount("1002", "John", 1000, 500)

registry.add(savings)
registry.add(current)

savings.deposit(1000)
savings.withdraw(300)
savings.add_interest()

current.deposit(500)
current.withdraw(1200)

print("\nFind Account")
account = registry.find("1001")

if account:
    account.statement()

print("\nUndo Last Transaction")
savings.undo_last()
savings.statement()

print("\nAll Accounts")
registry.list_all()
