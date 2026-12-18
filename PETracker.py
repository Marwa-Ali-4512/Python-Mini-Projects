
import csv
import os

FILE = "expenses.csv"

if not os.path.exists(FILE):
    with open(FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Category", "Amount"])

while True:
    print("\n  ✿  EXPENSE TRACKER  ✿  ")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        category = input("Enter expense category: ")

        try:
            amount = float(input("Enter amount: "))

            if amount <= 0:
                print("Amount must be greater than zero.")
                continue

            with open(FILE, "a", newline="") as f:
                writer = csv.writer(f)
                writer.writerow([category, amount])

            print("Expense added successfully!")

        except ValueError:
            print("Please enter a valid amount.")

    elif choice == "2":
        with open(FILE, "r") as f:
            reader = csv.reader(f)
            for row in reader:
                print(row)

    elif choice == "3":
        total = 0

        with open(FILE, "r") as f:
            reader = csv.DictReader(f)

            for row in reader:
                total += float(row["Amount"])

        print("Total Expenses:", round(total, 2))

    elif choice == "4":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice!")
