import csv
from datetime import datetime

FILE_NAME = "expenses.csv"

def add_transaction():
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")
    t_type = input("Enter type (income/expense): ")

    date = datetime.now().strftime("%Y-%m-%d")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, t_type, amount])

    print("Data saved successfully!\n")


def view_transactions():
    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)

            for row in reader:
                print(row)

    except FileNotFoundError:
        print("No data found.")


while True:
    print("\n1 Add Transaction")
    print("2 View Transactions")
    print("3 Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_transaction()

    elif choice == "2":
        view_transactions()

    elif choice == "3":
        break