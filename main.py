
from services.bankService import BankService
from models.bankAccount import BankAccount


bank = BankService()


while True:                        

    print(f"""
========== {BankAccount.bankName} BANK ==========        

1. Create Bank Account
2. Show All Accounts
3. Deposit
4. Withdraw
5. Show Balance
6. Show Transactions
7. Change Bank Name
8. Show Total Account Count
9. Make Payment

0. Exit

========================================
""")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:

            owner = input("Enter owner name: ")
            accountNumber = input("Enter account number: ")

            try:
                balance = float(input("Enter initial balance: "))
                bank.createAccount(owner, accountNumber, balance)

            except ValueError:
                print("Please enter a valid amount!")

        elif choice == 2:

            bank.showAllAccounts()

        elif choice == 3:

            accountNumber = input("Enter account number: ")

            try:
                amount = float(input("Enter amount: "))
                bank.deposit(accountNumber, amount)

            except ValueError:
                print("Please enter a valid amount!")

        elif choice == 4:

            accountNumber = input("Enter account number: ")

            try:
                amount = float(input("Enter amount: "))
                bank.withdraw(accountNumber, amount)

            except ValueError:
                print("Please enter a valid amount!")

        elif choice == 5:

            accountNumber = input("Enter account number: ")
            bank.showBalance(accountNumber)

        elif choice == 6:

            accountNumber = input("Enter account number: ")
            bank.showTransactions(accountNumber)

        elif choice == 7:

            newName = input("Enter new bank name: ")
            BankAccount.changeBankName(newName)

        elif choice == 8:

            BankAccount.showAllAccountCount()

        elif choice == 9:

            accountNumber = input("Enter account number: ")

            try:
                amount = float(input("Enter payment amount: "))
                paymentType = input("Choose payment type (cash/card): ").lower().strip()
                bank.makePayment(accountNumber,amount,paymentType)

            except ValueError:
                print("Please enter a valid amount!")

        elif choice == 0:
            print("Thank you for using our bank system!")
            break
        else:
            print("Invalid choice! Please try again.")

    except ValueError:
        print("Please enter a number!")





