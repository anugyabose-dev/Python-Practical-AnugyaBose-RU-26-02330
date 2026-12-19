# Name: Anugya Bose
# ERP: RU-26-02330
# Unit: 3
# Question: 3.1

class BankAccount:
    # class variables
    total_accounts = 0
    interest_rate = 4.0      # percent

    def __init__(self, acc_no, name, balance=0):
        self._acc_no = acc_no          # protected
        self.name = name
        self.__balance = balance       # private
        self.history = []              # transaction history
        BankAccount.total_accounts = BankAccount.total_accounts + 1
        self.history.append("Account opened with " + str(balance))

    def get_balance(self):
        return self.__balance

    def get_acc_no(self):
        return self._acc_no

    def deposit(self, amount):
        if amount <= 0:
            print("Amount must be positive")
            return
        self.__balance = self.__balance + amount
        self.history.append("Deposited " + str(amount))
        print("Deposit successful")

    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be positive")
        elif amount > self.__balance:      # overdraft protection
            print("Insufficient balance! Overdraft not allowed")
        else:
            self.__balance = self.__balance - amount
            self.history.append("Withdrew " + str(amount))
            print("Withdrawal successful")

    def transfer(self, other, amount):
        if amount <= 0:
            print("Amount must be positive")
        elif amount > self.__balance:
            print("Insufficient balance for transfer")
        else:
            self.__balance = self.__balance - amount
            other.__balance = other.__balance + amount
            self.history.append("Transferred " + str(amount) + " to " + str(other._acc_no))
            other.history.append("Received " + str(amount) + " from " + str(self._acc_no))
            print("Transfer successful")

    def show_history(self):
        print("Transaction history of", self.name)
        for h in self.history:
            print(" -", h)

    @classmethod
    def set_interest_rate(cls, rate):
        cls.interest_rate = rate

    @staticmethod
    def is_valid_acc_no(acc_no):
        # valid if it is 6 digits
        return acc_no.isdigit() and len(acc_no) == 6


accounts = {}    # account number -> object

while True:
    print("\n----- BANK MENU -----")
    print("1. Create account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Check balance")
    print("6. Transaction history")
    print("7. Change interest rate")
    print("8. Bank info")
    print("9. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        acc_no = input("Enter 6 digit account number: ")
        if not BankAccount.is_valid_acc_no(acc_no):
            print("Invalid account number")
        elif acc_no in accounts:
            print("Account already exists")
        else:
            name = input("Enter name: ")
            opening = float(input("Enter opening balance: "))
            accounts[acc_no] = BankAccount(acc_no, name, opening)
            print("Account created")

    elif choice in ["2", "3", "5", "6"]:
        acc_no = input("Enter account number: ")
        if acc_no not in accounts:
            print("Account not found")
        else:
            acc = accounts[acc_no]
            if choice == "2":
                acc.deposit(float(input("Enter amount: ")))
            elif choice == "3":
                acc.withdraw(float(input("Enter amount: ")))
            elif choice == "5":
                print("Balance:", acc.get_balance())
            else:
                acc.show_history()

    elif choice == "4":
        from_no = input("From account number: ")
        to_no = input("To account number: ")
        if from_no not in accounts or to_no not in accounts:
            print("Account not found")
        elif from_no == to_no:
            print("Cannot transfer to the same account")
        else:
            amount = float(input("Enter amount: "))
            accounts[from_no].transfer(accounts[to_no], amount)

    elif choice == "7":
        rate = float(input("Enter new interest rate: "))
        BankAccount.set_interest_rate(rate)
        print("Interest rate updated")

    elif choice == "8":
        print("Total accounts:", BankAccount.total_accounts)
        print("Interest rate:", BankAccount.interest_rate, "%")

    elif choice == "9":
        print("Thank you!")
        break

    else:
        print("Invalid choice")