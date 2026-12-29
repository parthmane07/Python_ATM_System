import json

account = {
    "name": "Parth",
    "PIN": 9370,
    "balance": 10000,
    "transaction_history": []
}

try:
    with open("account_info.json", "r") as f:
        data = json.load(f)

        account.update(data)
except FileNotFoundError:
    print("File not found...")

def save_account():
    with open("account_info.json", "w") as f:
        json.dump(account, f)

def pin_verification():
    remaining_attempt = 3
    while remaining_attempt != 0:
        try:
            if int(input("Enter PIN:")) == account["PIN"]:
                print("ATM access granted.")
                return True

            else:
                print("Access denied.")
                remaining_attempt -= 1
                print(remaining_attempt, "attempts remain...")

        except ValueError:
            print("Enter a number...")

    return False

def check_balance():
    print("Account holder:", account["name"])
    print("Balance:", account["balance"])

def deposit_money():
    try:
        deposit_ammount = int(input("Enter the deposit ammount:"))

        if deposit_ammount <= 0:
            print("Amount must be greater than zero.")

        else:
            account["balance"] += deposit_ammount
            print("Now your balance is:", account["balance"])
            # account["transaction_history"].append(f"Deposited {deposit_ammount}")
            account["transaction_history"].append({
                "type": "Deposit",
                "amount": deposit_ammount,
                "after_balance": account["balance"]
            })
            save_account()

    except ValueError:
        print("Enter a number...")

def withdraw_money():
    try:
        withdraw_ammount = int(input("Enter the withdraw ammount:"))

        if withdraw_ammount <= 0:
            print("Ammont must be greater than 0...")

        elif withdraw_ammount > account["balance"]:
            print("Not enough balance to withdraw...")

        else:
            account["balance"] -= withdraw_ammount
            print("Now your balance is:", account["balance"])
            account["transaction_history"].append({
                "type": "Withdraw",
                "amount": withdraw_ammount,
                "after_balance": account["balance"]
            })
            save_account()

    except ValueError:
        print("Enter a number...")

def show_transaction_history():
    if account["transaction_history"] == []:
        print("No Transactions...")

    else:
        serial_no = 1
        for i in account["transaction_history"]:
            print(serial_no,".",i)
            serial_no += 1

def change_pin():
    try:
        current_pin = int(input("Enter current PIN:"))
        if current_pin == account["PIN"]:
            new_pin = int(input("Enter new PIN:"))
            new_pin_conform = int(input("Conform new PIN:"))

            if new_pin > 9999 or new_pin < 1000:
                print("Lenght of PIN should be exactly 4...")
            
            elif new_pin == current_pin:
                print("New PIN cannot be current PIN...")
            
            elif new_pin == new_pin_conform:
                account["PIN"] = new_pin
                account["transaction_history"].append({
                    "type": "PIN Changed"
                })
                save_account()
                print("New PIN updated...")

            else:
                print("New PIN does not match...")

        else:
            print("Enter correct current PIN...")

    except ValueError:
        print("Enter a number...")

def menu_display():
    if pin_verification() == True:
        choice = 0
        while choice != 6:
            print("=================================")
            print("     1. Check Balance")
            print("     2. Deposit Money")
            print("     3. Withdraw Money")
            print("     4. Transaction History")
            print("     5. Change PIN")
            print("     6. Exit")

            try:
                choice = int(input("Enter choice no:"))

                if choice < 1 or choice > 6:
                    print("Please enter number from list...")

                elif choice == 1:
                    check_balance()

                elif choice == 2:
                    deposit_money()

                elif choice == 3:
                    withdraw_money()

                elif choice == 4:
                    show_transaction_history()

                elif choice == 5:
                    change_pin()

            except ValueError:
                print("Enter a number...")
        
        print("Thank you")


menu_display()
