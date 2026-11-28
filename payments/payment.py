class Payment:

    def pay(self, account, amount):
        raise NotImplementedError("Pay method must be implemented!")  # bu erroru ai dan arashdirdim , yeni helede emeliyat oldugu kimi qalibsa error verir 
                                                                      # yeni deyirki deyisiklik etmelisen 

class CashPayment(Payment):

    def pay(self, account, amount):
        print("Cash Payment selected.")

        account.withdraw(amount)


class CardPayment(Payment):

    def pay(self, account, amount):
        print("Card Payment selected.")

        account.withdraw(amount)
