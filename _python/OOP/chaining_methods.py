
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email
        self.account_balance = 0

    def make_deposit(self, amount):
        self.account_balance += amount
        return self

    def make_withdrawal(self, amount):
        self.account_balance -= amount
        return self

    def display_user_balance(self):
        print(f"User: {self.name}, Balance: ${self.account_balance}")
        return self

    def transfer_money(self, other_user, amount):
        self.account_balance -= amount
        other_user.account_balance += amount
        return self


# Create three users
user1 = User("Rana", "rana@email.com")
user2 = User("Sara", "sara@email.com")
user3 = User("Ahmad", "ahmad@email.com")


# First user
user1.make_deposit(100).make_deposit(200).make_deposit(300).make_withdrawal(150).display_user_balance()


# Second user
user2.make_deposit(400).make_deposit(200).make_withdrawal(100).make_withdrawal(50).display_user_balance()


# Third user
user3.make_deposit(500).make_withdrawal(100).make_withdrawal(50).make_withdrawal(150).display_user_balance()


# Bonus
print("After transferring money:")

user1.transfer_money(user3, 100).display_user_balance()
user3.display_user_balance()
