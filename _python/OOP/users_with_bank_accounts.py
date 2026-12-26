
class BankAccount:
    def __init__(self, int_rate=0.01, balance=0):
        self.int_rate = int_rate
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        return self

    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
        else:
            print("Insufficient funds: Charging a $5 fee")
            self.balance -= 5
        return self

    def display_account_info(self):
        print(f"Balance: ${self.balance:.2f}")
        return self

    def yield_interest(self):
        if self.balance > 0:
            self.balance += self.balance * self.int_rate
        return self


class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email
        self.account = BankAccount(int_rate=0.02, balance=0)

    def make_deposit(self, amount):
        self.account.deposit(amount)
        return self

    def make_withdrawal(self, amount):
        self.account.withdraw(amount)
        return self

    def display_user_balance(self):
        print(f"User: {self.name}, Balance: ${self.account.balance:.2f}")
        return self


# Create users
user1 = User("Rana", "rana@email.com")
user2 = User("Sara", "sara@email.com")

user1.make_deposit(500).make_deposit(200).make_withdrawal(100).display_user_balance()

user2.make_deposit(400).make_withdrawal(150).display_user_balance()


# Sensei Bonus
class MultiAccountUser(User):
    def __init__(self, name, email):
        super().__init__(name, email)
        self.accounts = {
            "checking": self.account,
            "savings": BankAccount(int_rate=0.03, balance=0)
        }

    def make_deposit(self, amount, account_type):
        self.accounts[account_type].deposit(amount)
        return self

    def make_withdrawal(self, amount, account_type):
        self.accounts[account_type].withdraw(amount)
        return self

    def display_user_balance(self, account_type):
        balance = self.accounts[account_type].balance
        print(f"User: {self.name}, {account_type} Balance: ${balance:.2f}")
        return self


print("\nSensei Bonus:")

user3 = MultiAccountUser("Ahmad", "ahmad@email.com")

user3.make_deposit(500, "checking").make_withdrawal(100, "checking").display_user_balance("checking")

user3.make_deposit(1000, "savings").make_withdrawal(200, "savings").display_user_balance("savings")
