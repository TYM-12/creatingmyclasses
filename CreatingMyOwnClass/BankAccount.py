class BankAccount:
    def __init__(self, balance, id, account_number, owner):
        self.balance = balance
        self.id = id
        self.account_number = account_number
        self.owner = owner
    def withdraw(self, amount):
        if amount > self.balance:
            print(f"Insufficient funds, balance is {self.balance}.")
        else:
            self.balance -= amount
            print(f"You withdrew {amount}. Account balance is {self.balance}")
    def deposit(self, amount):
        self.balance += amount
        print(f"You deposited {amount}. Account balance is {self.balance}")
    def transfer(self, amount, account):
        if amount > self.balance:
            print(f"Insufficient funds, balance is {self.balance}.")
        else:
            account.balance+= amount
            self.balance -= amount
            print(f"Successfully transferred {amount} to {account.owner}. Account balance is {self.balance}.")
my_account = BankAccount(balance=500, id=100, account_number="100", owner="James")
my_2nd_account = BankAccount(balance=500, id=200, account_number="200", owner="Henry")
my_account.withdraw(200)
my_account.deposit(200)
my_account.transfer(100, my_2nd_account)
