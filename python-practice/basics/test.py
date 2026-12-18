import json
import os
from datetime import datetime 

FILE_NAME = "transactions.json"

# load transactions 
def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []
# save transactions
def save_data(transactions):
    with open(FILE_NAME, "w") as file:
        json.dump(transactions, file, indent=4)

# add a new transaction
def add_transaction(transactions):

    print("\n---NEW TRANSACTION---")

    transaction_type = input("type (income/expense):").lower()
    
    if transaction_type not in ["income", "expense"]:
        print("invalid transaction type!")
        return

    try:
        amount = float(input("amount:"))

        if amount <= 0:
            print("amount must be greater than zero!")
            return

    except ValueError:
        print("please enter a valid number!")
        return

    category = input("category: ")
    note = input("description: ")

    transaction = {
        "id": max([t["id"] for t in transactions], default=0) + 1 ,
        "type": transaction_type,
        "amount": amount,
        "category": category,
        "note": note,
        "date": 
    datetime.now().strftime("%Y-%m-%d")
    }
    transactions.append(transaction)
    save_data(transactions)

    print("Transaction saved successfully!")

# show all transactions
def show_transactions(transactions):

    print("\n---TRANSACTION HISTORY---")

    if not transactions:
        print("No transactions found.")
        return

    for t in transactions:
        print("-" * 40)
        print("ID:", t["id"])
        print("type:", t["type"])
        print("amount:", f'{t["amount"]:,.2f}')
        print("category:",t["category"])
        print("description:",t["note"])
        print("date:", t["date"])


#calculate balance 
def show_balance(transactions):

    income = sum(t["amount"] for t in transactions
        if t["type"] == "income"  )

    expenses = sum(t["amount"] for t in transactions
    if t["type"] == "expenses")
    
    balance = income = expenses

    print("\n---ACCOUNT SUMMARY---")
    print(f"total income:  {income:,.2f}")
    print(f"total expense: {expenses:,.2f}")
    print(f"balance:       {balance:,.2f}")

#delete a transaction
def delete_transaction(transactions):

    try:
        transaction_id = int(input("Enter transaction ID: "))
    except ValueError:
        print("Invalid ID!")
        return
    
    for t in transactions:
        if t["id"] == transaction_id:
            transactions.remove(t)
            save_data(transactions)
            print("transaction deleted!")
            return

    print("Transaction not found!")

#Main program
def main():

    transactions = load_data()

    while True:

        print("\n" + "=" * 40)
        print("       personal expense tracker")
        print("=" * 40)

        print("1. add transaction")
        print("2. show transactions")
        print("3. account summary")
        print("4. delete transaction")
        print("5. exit")

        choice = input("\nselect an option: ")
        if choice == "1": add_transaction(transactions)
        elif choice == "2": show_transactions(transactions)
        elif choice == "3": show_balance(transactions)
        elif choice == "4": delete_transaction(transactions)
        elif  choice == "5":
            print("Goodbye!")
            break
        else:
            print("invalid choice!")

if __name__ == "__main__":
    main()