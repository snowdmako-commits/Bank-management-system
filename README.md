# 🏦 Bank Management System

## 📌 About the Project

Bank Management System is a console-based application developed using Python. This project allows users to create and manage bank accounts, perform deposits and withdrawals, check balances, view transaction history, and make payments.

The project is developed using Object-Oriented Programming (OOP) concepts and a modular structure.

## 🚀 Features

- Create Bank Account
- Show All Accounts
- Deposit Money
- Withdraw Money
- Show Account Balance
- Show Transaction History
- Change Bank Name
- Show Total Account Count
- Make Cash Payment
- Make Card Payment

## 🛠️ Technologies Used

- Python
- Object-Oriented Programming (OOP)
- Data Classes
- Class Methods
- Static Methods
- Inheritance
- Polymorphism
- Exception Handling

## 📂 Project Structure

```text
BankManagementSystem/
│
├── models/
│   ├── bankAccount.py
│   └── transaction.py
│
├── payments/
│   └── payment.py
│
├── services/
│   └── bankService.py
│
└── main.py
```

## 📚 OOP Concepts

**1. Encapsulation**
- Bank account information and operations are managed inside the BankAccount class.

**2. Class Method**
- Used to change the bank name.
- Used to display the total number of accounts.

**3. Static Method**
- Used to validate deposit and withdrawal amounts.

**4. Data Class**
- Transaction class stores transaction information using the `@dataclass` decorator.

**5. Inheritance**
- CashPayment and CardPayment inherit from the Payment class.

**6. Polymorphism**
- Both payment classes implement their own `pay()` method.

## ⚙️ Installation and Usage

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Open the project folder:

```bash
cd BankManagementSystem
```

3. Run the application:

```bash
python main.py
```

## 👨‍💻 Author

Developed as a Python OOP practice project.

---

⭐ Thank you for checking out my Bank Management System project!
