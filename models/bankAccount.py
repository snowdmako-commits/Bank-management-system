class BankAccount:

    bankName = "ABB"
    countOfUsers = 0

    def __init__(self, owner, accountNumber, balance=0):
        self.owner = owner
        self.accountNumber = accountNumber
        self.balance = balance

        BankAccount.countOfUsers += 1
        self.transactions = []

    @staticmethod
    def validateAmount(amount):
        if amount <= 0:
            raise ValueError("Amount must be greater than zero!")

        return True

    def deposit(self, amount):
        try:
            self.validateAmount(amount)
            self.balance += amount

            from models.transaction import Transaction

            transaction = Transaction(len(self.transactions) + 1,"Deposit",amount,self.accountNumber)

            self.transactions.append(transaction)

            print(f"{amount} AZN deposited successfully!")

        except ValueError as e:
            print(e)

    def withdraw(self, amount):
        try:
            self.validateAmount(amount)

            if amount > self.balance:
                raise ValueError("Insufficient balance!")

            self.balance -= amount

            from models.transaction import Transaction

            transaction = Transaction(len(self.transactions) + 1,"Withdraw",amount,self.accountNumber)

            self.transactions.append(transaction)

            print(f"{amount} AZN withdrawn successfully!")

        except ValueError as e:
            print(e)

    def show_balance(self):
        print(f"Owner: {self.owner}")
        print(f"Account Number: {self.accountNumber}")
        print(f"Balance: {self.balance} AZN")

    def showTransactions(self):
        if not self.transactions:
            print("No transactions found!")
            return

        for transaction in self.transactions:
            print(transaction)


    @classmethod
    def showAllAccountCount(cls):
        print(f"Total Accounts: {cls.countOfUsers}")

    @classmethod
    def changeBankName(cls, name):
        try:
            if not name.strip():
                raise ValueError("Bank name cannot be empty!")

            cls.bankName = name
            print(f"Bank name changed to {cls.bankName}")

        except ValueError as e:
            print(e)
