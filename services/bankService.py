from models.bankAccount import BankAccount
from payments.payment import CashPayment, CardPayment

class BankService:

    def __init__(self):
        self.accounts = []

    def createAccount(self, owner, accountNumber, balance=0):

        try:
            if not owner.strip():
                raise ValueError("Owner name cannot be empty!")

            if not accountNumber.strip():
                raise ValueError("Account number cannot be empty!")

            if balance < 0:
                raise ValueError("Balance cannot be negative!")

            for account in self.accounts:
                if account.accountNumber == accountNumber:
                    raise ValueError("Account already exists!")

            account = BankAccount(owner, accountNumber, balance)

            self.accounts.append(account)
            print("Bank account created successfully!")

        except ValueError as e:
            print(e)

    def showAllAccounts(self):
        if not self.accounts:
            print("No accounts found!")
            return

        for account in self.accounts:
            account.show_balance()
            print("-" * 30)

    def findAccount(self, accountNumber):
        for account in self.accounts:
            if account.accountNumber == accountNumber:
                return account

        print("Account not found!")
        return None

    def deposit(self, accountNumber, amount):
        account = self.findAccount(accountNumber)

        if account:
            account.deposit(amount)

    def withdraw(self, accountNumber, amount):
        account = self.findAccount(accountNumber)

        if account:
            account.withdraw(amount)

    def showBalance(self, accountNumber):
        account = self.findAccount(accountNumber)

        if account:
            account.show_balance()

    def showTransactions(self, accountNumber):
        account = self.findAccount(accountNumber)

        if account:
            account.showTransactions()

    def makePayment(self, accountNumber, amount, paymentType):
        account = self.findAccount(accountNumber)

        if not account:
            return 
        try:
            if paymentType == "cash":
                payment = CashPayment()

            elif paymentType == "card":
                payment = CardPayment()

            else:
                raise ValueError("Invalid payment type!")

            payment.pay(account, amount)

        except ValueError as e:
            print(e)

