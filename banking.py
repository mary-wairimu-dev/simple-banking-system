# Simple Banking System

account = {
    'name' : " ",
    'balance' : 0,
    'transactions': []
}

# Create account
def create_account():
    name = input("Enter your name: ")
    account["name"] = name
    print(f"Welcome, {name}!")

# Deposit money
def deposit():
    amount = float(input("Enter deposit amount: "))

    if amount > 0:
        account["balance"] += amount
        account["transactions"].append(f"Deposited £{amount}")
        print(f"Deposited £{amount}. New balance: £{account['balance']}")
    else:
        print("Invalid amount")

# Withdraw money
def withdraw():
    amount = float(input("Enter withdrawal amount: "))

    if amount > account["balance"]:
        print("Insufficient funds")
    elif amount <= 0:
        print("Invalid amount")
    else:
        account["balance"] -= amount
        account["transactions"].append(f"Withdrew £{amount}")
        print(f"Withdrew £{amount}. New balance: £{account['balance']}")

# View balance
def view_balance():
    print(f"Current balance: £{account['balance']}")

# View transactions
def view_transactions():
    print("Transaction History:")
    for t in account["transactions"]:
        print("-", t)

# Menu system
def menu():
    create_account()

    while True:
        print("\n--- BANK MENU ---")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. View Balance")
        print("4. View Transactions")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            deposit()
        elif choice == "2":
            withdraw()
        elif choice == "3":
            view_balance()
        elif choice == "4":
            view_transactions()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option")

menu()
