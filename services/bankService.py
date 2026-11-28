from models.bankAccount import BankAccount
from payments.payment import CashPayment, CardPayment

class BankService:

    def __init__(self):
        self.accounts = []
