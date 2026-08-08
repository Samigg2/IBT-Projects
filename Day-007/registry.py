from bank import Account


class AccountRegistry:
    def __init__(self):
        self.accounts = {}

    def add(self, account):
        self.accounts[account.number] = account

    def find(self, number):
        return self.accounts.get(number)

    def ordered_list(self):
        return sorted(self.accounts.values(), key=lambda account: account.number)


# Simple test
registry = AccountRegistry()

a1 = Account("1001", "Samuel", 1000)
a2 = Account("1002", "Abel", 1500)
a3 = Account("1003", "John", 800)

registry.add(a1)
registry.add(a2)
registry.add(a3)

print("Find:", registry.find("1002").owner)

for account in registry.ordered_list():
    print(account.number, account.owner, account.balance)
