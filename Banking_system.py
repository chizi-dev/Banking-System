
import random
import string

class BankingSystem:

    def __init__(self):
        self.account_number_list = {}
        self.transaction_list = []
        self.account_number_store = []


    def create_account(self):
        choice = input("Do you want to create account-Yes/No?: ").strip().title()
        while choice == "" or choice not in ["Yes","No"]:
            print("Invalid Input")
            choice = input("Do you want to create account-Yes/No?: ").strip().title()

        if choice == "Yes":
            account_name = input("Enter user preferred account name: ").strip().title()
            while account_name == "" or not account_name.replace(" ","").isalpha():
                print("Account name cannot be empty and must be Alphabets")
                account_name = input("Enter user preferred account name: ").strip().title()

            account_type = input("Enter Account Type, Savings or Current: ").strip().title()
            while account_type == "" or account_type not in ["Savings","Current"]:
                print("Enter a valid account type, Cannot be blank")
                account_type = input("Enter Account Type, Savings or Current: ").strip().title()

            while True:
                numbers = random.sample(string.digits,6)
                const = ["2","0","5","9"]
                random.shuffle(numbers)
                const_numbers = const + numbers
                account_number_str = "".join(const_numbers)
                account_number = int(account_number_str)

                if account_number in self.account_number_store:
                    print("Account number already taken")
                    continue
                print(f"This is your account number {account_number}\nPlease Keep It Safe")
                self.account_number_store.append(account_number)
                break

            self.account_number_list[account_number] = {
                "Account Name": account_name,
                "Account Type": account_type,
                "Account Balance": 0
            }

            account_history = {}
            account_info = "Account successfully created"
            account_history[account_number] = account_info

            self.transaction_list.append(account_history)

            return True

        else:
            print("Hope you bank with us soon")
            return False


    def deposit_money(self):

        account_number = int(input("Enter your account number to proceed: "))
        if (account_number == "" or
               account_number not in self.account_number_store):
            print("Error: Empty,Invalid or Wrong Account Number. Try again!")
            return

        deposit_amount_str = input("how much do you want to deposit: ").strip()
        while deposit_amount_str == "" or not deposit_amount_str.isdigit():
            print("Deposit cannot be empty and must be digit")
            deposit_amount_str = input("how much do you want to deposit: ").strip()
        deposit_amount = int(deposit_amount_str)
        if deposit_amount <= 0:
            print("Deposit cannot be Zero or a Negative Number")
            return

        account = self.account_number_list[account_number]
        account["Account Balance"] += deposit_amount
        print("Amount Deposited Successfully")

        account_history = {}
        account_info = f"{deposit_amount} successfully deposited"
        account_history[account_number] = account_info

        self.transaction_list.append(account_history)


    def withdraw_money(self):


        account_number = int(input("Enter your account number to proceed: "))
        if (account_number == "" or
                account_number not in self.account_number_list):
            print("Error: Empty,Invalid or Wrong Account Number. Try again!")
            return
        account = self.account_number_list[account_number]

        withdrawal_amount_str = input("how much do you want to withdraw: ").strip()
        while withdrawal_amount_str == "" or not withdrawal_amount_str.isdigit():
            print("Withdrawal cannot be empty and must be digit")
            withdrawal_amount_str = input("how much do you want to deposit: ").strip()
        withdrawal_amount = int(withdrawal_amount_str)
        if withdrawal_amount <= 0:
            print("Withdrawals must be greater than zero")
            return
        elif withdrawal_amount > account["Account Balance"]:
            print("Insufficient Funds")
            return
        else:
            account["Account Balance"] -= withdrawal_amount
            print("Amount withdrawn")


            account_history = {}
            account_info = f"{withdrawal_amount} successfully withdrawn"

            account_history[account_number] = account_info

            self.transaction_list.append(account_history)
            return


    def check_balance(self):

        account_number = int(input("Enter your account number to proceed: "))
        # account = self.account_number_list[account_number]
        if (account_number == "" or
                account_number not in self.account_number_store):
            print("Error: Empty,Invalid or Wrong Account Number. Try again!")
            return
        account = self.account_number_list[account_number]
        for acc,info in account.items():
            print(f"{acc}: {info}")
        return


    def transfer_money(self):

        sender_account_number = int(input("Enter sender account number: ").strip())
        if (sender_account_number == "" or
                sender_account_number not in self.account_number_store):
            print("Account Number does not exist")
            return

        receiver_account_number = int(input("Enter receiver account number: "))
        if (receiver_account_number == "" or
                receiver_account_number not in self.account_number_store):
            print("Account Number does not exist")
            return

        if sender_account_number == receiver_account_number:
            print("Sender and receiver cannot be the same account")
            return

        while True:
            try:
                amount = int(input("Enter amount: "))
                if amount <= 0:
                    print("Cannot transfer a Negative amount or Zero")
                    continue
                break
            except ValueError:
                print("Enter a valid input")

        account = self.account_number_list[sender_account_number]
        if account["Account Balance"] == 0 or account["Account Balance"] <= amount:
            print("Insufficient funds")
            return

        account["Account Balance"] -= amount
        print("Transfer completed, Your balance is", account["Account Balance"])

        # sender_account_number = {
        #     "Transfer History": f"Your transfer to {receiver_account_number} is successful"
        # }
        # self.transaction_list.append(sender_account_number)
        account_list = {}
        account_info = "Transfer completed, Your balance is", account["Account Balance"]
        account_list[sender_account_number] = account_info

        self.transaction_list.append(account_list)

        accounts = self.account_number_list[receiver_account_number]
        accounts["Account Balance"] += amount
        print("Credit Alert, You have received", amount, "Your balance is",accounts["Account Balance"])

        account_list = {}
        account_info = f"You received {amount} from {sender_account_number} and has been deposited to your account"
        account_list[receiver_account_number] = account_info

        self.transaction_list.append(account_list)
        return


    def view_account(self):
        account_number = int(input("Enter your account number to proceed: "))
        if (account_number == "" or
                account_number not in self.account_number_store):
            print("Error: Empty,Invalid or Wrong Account Number. Try again!")
            return

        for account_number,info in self.account_number_list.items():
            print(account_number)
            for keys,details in info.items():
                print(f"{keys}: {details}")

        return


    def delete_account(self):
        account_number = int(input("Enter your account number to proceed: "))
        if (account_number == "" or
                account_number not in self.account_number_store):
            print("Error: Empty,Invalid or Wrong Account Number. Try again!")
            return

        question = input("Are you sure you want to delete account?(Yes/No): ").strip().title()
        while question == "" or question not in ["Yes","No"]:
            print("Invalid input")
            question = input("Are you sure you want to delete account?(Yes/No): ").strip().title()

        if self.account_number_list[account_number]["Account Balance"] == 0:
            del self.account_number_list[account_number]
            self.account_number_store.remove(account_number)
            print("Account deleted")
            return
        else:
            print("Sorry, You have a non-zero balance, Please visit our Office")
            return


    def view_all_accounts(self):
        if len(self.account_number_list) == 0:
            print("There are currently no accounts")
            return

        for account,info in self.account_number_list.items():
            for key,details in info.items():
                print(f"{account}->{key}: {details}")

        return

    def transaction_history(self):

        if len(self.transaction_list) == 0:
            print("No information to display at this time")
            return


        account_number = int(input("Enter your account number to proceed: "))
        if (account_number == "" or
                account_number not in self.account_number_store):
            print("Cannot be empty or invalid account number")
            return

        for i in self.transaction_list:
            for j,k in i.items():
             if account_number == j:
                 print(f"{j}: {k}")
        return

    def menu(self):

        option = ["Create Account","Deposit","Withdraw","Transfer","Check Balance"
                  ,"View Account Details","View Transaction History",
                  "View All Accounts","Delete Account","Exit"]

        for i,choice in enumerate(option,start=1):
            print(f"{i}-{choice}")

        return

    def run(self):

        while True:
            self.menu()

            while True:
                try:
                    choice = int(input("Enter option: "))
                    if choice == "":
                        print("Cannot be blank")
                        continue
                    elif  choice not in [1,2,3,4,5,6,7,8,9,10]:
                        print("Invalid input")
                        continue

                    break

                except ValueError:
                    print("Input must be numerical and in option")

            if choice == 1:
                self.create_account()
            elif choice == 2:
                self.deposit_money()
            elif choice == 3:
                self.withdraw_money()
            elif choice == 4:
                self.transfer_money()
            elif choice == 5:
                self.check_balance()
            elif choice == 6:
                self.view_account()
            elif choice == 7:
                self.transaction_history()
            elif choice == 8:
                self.view_all_accounts()
            elif choice == 9:
                self.delete_account()
            else:
                return

            should_continue = input("Do you wish to continue? Yes or No: ").strip().title()
            if should_continue == "" or should_continue not in ["Yes","No"]:
                print("Enter a valid command")
                continue
            if should_continue == "No":
                print("Thanks for your time")
                break


user1 = BankingSystem()
user1.run()