class ATM:

    def __init__(self, username, pin, balance):
        self.__username = username
        self.__pin = pin
        self.__balance = balance

    def login(self):
        pin = input("Enter PIN: ")

        if pin == self.__pin:
            print("\nLogin Successful!")
            self.menu()
        else:
            print("Invalid PIN.")

    def menu(self):
        while True:
            print("\n====== ATM MENU ======")
            print("1. Balance Inquiry")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.check_balance()

            elif choice == "2":
                self.deposit()

            elif choice == "3":
                self.withdraw()

            elif choice == "4":
                print("Thank you for using our ATM.")
                break

            else:
                print("Invalid Choice.")

    def check_balance(self):
        print("Current Balance: ₹", self.__balance)

    def deposit(self):
        amount = float(input("Enter amount to deposit: ₹"))

        if amount > 0:
            self.__balance += amount
            print("Deposit Successful.")
            print("Updated Balance: ₹", self.__balance)
        else:
            print("Invalid Amount.")

    def withdraw(self):
        amount = float(input("Enter amount to withdraw: ₹"))

        if amount <= 0:
            print("Invalid Amount.")

        elif amount > self.__balance:
            print("Insufficient Balance.")

        else:
            self.__balance -= amount
            print("Withdrawal Successful.")
            print("Remaining Balance: ₹", self.__balance)

users = {
    "rahul": ATM("rahul", "5678", 8000),
    "simran": ATM("simran", "1111", 10000)
}

print("===== ATM Simulation System =====")

username = input("Enter Username: ")

if username in users:
    users[username].login()
else:
    print("Invalid Username.")