
from pathlib import Path
from datetime import datetime

# File locations
DATA_FOLDER = Path("data")
ACCOUNT_FILE = DATA_FOLDER / "account.txt"
TRANSACTION_FILE = DATA_FOLDER / "transactions.txt"

# Create data folder and files
DATA_FOLDER.mkdir(exist_ok=True)
ACCOUNT_FILE.touch(exist_ok=True)
TRANSACTION_FILE.touch(exist_ok=True)


# Create a new bank account
def create_account():
    name = input("Enter account holder name: ").strip()

    if not name:
        print("Name cannot be empty!")
        return

    account_number = input("Enter account number: ").strip()

    if not account_number:
        print("Account number cannot be empty!")
        return

    if ACCOUNT_FILE.read_text(encoding="utf-8").strip():
        print("An account already exists!")
        return

    with open(ACCOUNT_FILE, "w", encoding="utf-8") as file:
        file.write(name + "\n")
        file.write(account_number + "\n")
        file.write("0.00\n")

    print("Account created successfully!")


# Read account details
def get_account():
    content = ACCOUNT_FILE.read_text(
        encoding="utf-8"
    ).strip().splitlines()

    if len(content) < 3:
        return None

    return {
        "name": content[0],
        "account_number": content[1],
        "balance": float(content[2])
    }


# Save updated balance
def save_balance(balance):
    account = get_account()

    with open(ACCOUNT_FILE, "w", encoding="utf-8") as file:
        file.write(account["name"] + "\n")
        file.write(account["account_number"] + "\n")
        file.write(f"{balance:.2f}\n")


# Record transaction
def record_transaction(transaction_type, amount, balance):
    date_time = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    with open(
        TRANSACTION_FILE, "a", encoding="utf-8"
    ) as file:
        file.write(
            f"{date_time} | {transaction_type} | "
            f"Amount: Rs.{amount:.2f} | "
            f"Balance: Rs.{balance:.2f}\n"
        )


# Check account balance
def check_balance():
    account = get_account()

    if account is None:
        print("Please create an account first!")
        return

    print(f"Account Holder: {account['name']}")
    print(f"Account Number: {account['account_number']}")
    print(f"Current Balance: Rs.{account['balance']:.2f}")


# Deposit money
def deposit_money():
    account = get_account()

    if account is None:
        print("Please create an account first!")
        return

    try:
        amount = float(input("Enter deposit amount: Rs."))
    except ValueError:
        print("Please enter a valid amount!")
        return

    if amount <= 0:
        print("Amount must be greater than zero!")
        return

    new_balance = account["balance"] + amount

    save_balance(new_balance)
    record_transaction("Deposit", amount, new_balance)

    print(f"Rs.{amount:.2f} deposited successfully!")
    print(f"New Balance: Rs.{new_balance:.2f}")


# Withdraw money
def withdraw_money():
    account = get_account()

    if account is None:
        print("Please create an account first!")
        return

    try:
        amount = float(input("Enter withdrawal amount: Rs."))
    except ValueError:
        print("Please enter a valid amount!")
        return

    if amount <= 0:
        print("Amount must be greater than zero!")
        return

    if amount > account["balance"]:
        print("Insufficient balance!")
        return

    new_balance = account["balance"] - amount

    save_balance(new_balance)
    record_transaction("Withdrawal", amount, new_balance)

    print(f"Rs.{amount:.2f} withdrawn successfully!")
    print(f"Remaining Balance: Rs.{new_balance:.2f}")


# View transaction history
def transaction_history():
    if not TRANSACTION_FILE.read_text(
        encoding="utf-8"
    ).strip():
        print("No transactions available.")
        return

    print("\n===== TRANSACTION HISTORY =====")

    with open(
        TRANSACTION_FILE, "r", encoding="utf-8"
    ) as file:
        print(file.read())


# Main banking menu
def main():
    while True:
        print("\n===== SIMPLE BANKING APPLICATION =====")
        print("1. Create Account")
        print("2. Check Balance")
        print("3. Deposit Money")
        print("4. Withdraw Money")
        print("5. Transaction History")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            create_account()

        elif choice == "2":
            check_balance()

        elif choice == "3":
            deposit_money()

        elif choice == "4":
            withdraw_money()

        elif choice == "5":
            transaction_history()

        elif choice == "6":
            print("Thank you for using Simple Banking Application!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
