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
