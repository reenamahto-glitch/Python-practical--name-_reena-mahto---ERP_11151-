# Name: <Your Name> | Roll No: <Your Roll No> | Unit: 3 | Question: 3.1


class BankAccount:
    total_accounts = 0       # class variable
    interest_rate = 4        # class variable

    def __init__(self, acc_no, name, balance):
        self._acc_no = acc_no          # protected
        self.name = name
        self.__balance = balance       # private
        self.history = ["Account opened with " + str(balance)]
        BankAccount.total_accounts += 1

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        self.__balance += amount
        self.history.append("Deposited " + str(amount))

    def withdraw(self, amount):
        if amount > self.__balance:    # overdraft protection
            print("Not enough balance!")
        else:
            self.__balance -= amount
            self.history.append("Withdrew " + str(amount))

    def transfer(self, other, amount):
        if amount > self.__balance:
            print("Not enough balance!")
        else:
            self.withdraw(amount)
            other.deposit(amount)
            print("Transfer done")

    @classmethod
    def change_rate(cls, rate):
        cls.interest_rate = rate

    @staticmethod
    def valid_acc_no(acc_no):
        return acc_no.isdigit() and len(acc_no) == 4


accounts = {}

while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Show 6.Change rate 0.Exit")
    ch = input("Choice: ")
    if ch == "1":
        no = input("Account number (4 digits): ")
        if not BankAccount.valid_acc_no(no):
            print("Invalid account number")
        else:
            accounts[no] = BankAccount(no, input("Name: "), int(input("Opening balance: ")))
    elif ch == "2":
        accounts[input("Account no: ")].deposit(int(input("Amount: ")))
    elif ch == "3":
        accounts[input("Account no: ")].withdraw(int(input("Amount: ")))
    elif ch == "4":
        a = accounts[input("From account: ")]
        b = accounts[input("To account: ")]
        a.transfer(b, int(input("Amount: ")))
    elif ch == "5":
        acc = accounts[input("Account no: ")]
        print(acc.name, "| Balance:", acc.get_balance())
        print(acc.history)
        print("Total accounts:", BankAccount.total_accounts,
              "| Interest rate:", BankAccount.interest_rate)
    elif ch == "6":
        BankAccount.change_rate(int(input("New rate: ")))
    elif ch == "0":
        break
