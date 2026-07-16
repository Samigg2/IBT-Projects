class Account:

    def __init__(self, account_number, account_holder, balance):
        self.account_number = account_number
        self.account_holder = account_holder
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount
        print("Deposit successful.")

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawal successful.")
        else:
            print("Insufficient balance.")

    def get_balance(self):
        return self.__balance

    def add_balance(self, amount):
        self.__balance += amount


class SavingsAccount(Account):

    def __init__(self, account_number, account_holder, balance, interest_rate):
        super().__init__(account_number, account_holder, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.get_balance() * self.interest_rate
        self.add_balance(interest)
        print("Interest added.")


# Main Program

my_account = SavingsAccount("1001", "Samuel", 5000, 0.05)

print("Account Number:", my_account.account_number)
print("Account Holder:", my_account.account_holder)
print("Balance:", my_account.get_balance(), "ETB")

print()

my_account.deposit(1000)
my_account.withdraw(2000)
my_account.add_interest()

print()

print("Current Balance:", my_account.get_balance(), "ETB")