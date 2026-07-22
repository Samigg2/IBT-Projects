class Account:

    def __init__(self, account_number, account_holder, balance):
        self.account_number = account_number
        self.account_holder = account_holder
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Deposit successful.")
        else:
            print("Amount must be positive.")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawal successful.")
        else:
            print("Insufficient balance.")

    def get_balance(self):
        return self.__balance

    def add_balance(self, amount):
        self.__balance += amount

    def statement(self):
        print("Account Holder:", self.account_holder)
        print("Account Number:", self.account_number)
        print("Balance:", self.get_balance(), "ETB")


class SavingsAccount(Account):

    def __init__(self, account_number, account_holder, balance, interest_rate):
        super().__init__(account_number, account_holder, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.get_balance() * self.interest_rate
        self.add_balance(interest)
        print("Interest added.")

    # Method Overriding
    def statement(self):
        print("----- Savings Account -----")
        super().statement()


class CurrentAccount(Account):

    def __init__(self, account_number, account_holder, balance, overdraft):
        super().__init__(account_number, account_holder, balance)
        self.overdraft = overdraft

    # Method Overriding
    def withdraw(self, amount):
        if amount <= self.get_balance() + self.overdraft:
            self.add_balance(-amount)
            print("Withdrawal successful.")
        else:
            print("Overdraft limit exceeded.")

    # Method Overriding
    def statement(self):
        print("----- Current Account -----")
        super().statement()


# Main Program

print("Creating Accounts...\n")

saving = SavingsAccount("1001", "Samuel", 5000, 0.05)
current = CurrentAccount("1002", "John", 1000, 500)

saving.add_interest()
current.withdraw(1200)

print()

accounts = [saving, current]

print("Account Statements\n")

for account in accounts:
    account.statement()
    print()