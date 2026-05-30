# Expense Tracker Project

expenses = []


# Function to add expense
def add_expense():

    category = input("Enter category: ")
    amount = int(input("Enter amount: "))

    expense = {
        "category": category,
        "amount": amount
    }

    expenses.append(expense)

    print("Expense Added Successfully!\n")


# Function to show all expenses
def show_expenses():

    if len(expenses) == 0:
        print("No expenses found.\n")

    else:
        print("\n===== All Expenses =====")

        for item in expenses:
            print(item["category"], ":", item["amount"])

        print()


# Function to show total expense
def total_expense():

    total = 0

    for item in expenses:
        total = total + item["amount"]

    print("Total Expense =", total)

    # Budget warning
    if total > 5000:
        print("Warning! Budget crossed!")

    print()


# Function to save data into file
def save_file():

    file = open("expenses.txt", "w")

    for item in expenses:

        file.write(
            item["category"] +
            " : " +
            str(item["amount"]) +
            "\n"
        )

    file.close()

    print("Data Saved in File!\n")


# Main Menu
while True:

    print("===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. Show Expenses")
    print("3. Show Total Expense")
    print("4. Save to File")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        show_expenses()

    elif choice == "3":
        total_expense()

    elif choice == "4":
        save_file()

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice\n")
             