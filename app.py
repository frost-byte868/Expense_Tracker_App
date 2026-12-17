def expense_tracker():
    expenses = []
    print("\n-----------------------------------Welcome to the Expense Tracker-----------------------------------")

    while True:
        choice = input(
            "\n1. Add Expense\n"
            "2. View All Expenses & Total\n"
            "3. Delete an Expense\n"
            "4. Exit\n"
            "Enter Your Choice : "
        ).strip() #removes leading and trailing whitespace (such as accidental spaces, tabs, or newlines) from whatever text the user types before pressing Enter.

        if choice == "1":
            title = input("Enter expense title (e.g., Lunch, Bus fare) : ").strip()
            if title == "":
                print("Title cannot be empty.")
                continue

            while True:
                amount_str = input("Enter amount : ").strip()
                try:
                    amount = float(amount_str)
                    if amount <= 0:
                        print("Amount must be greater than 0. Try again.")
                        continue
                    break
                except ValueError:
                    print("Invalid amount. Please enter a number (e.g., 50 or 12.75).")

            expenses.append({"title": title, "amount": amount})
            print(f"-----------------------------------Added '{title}' ({amount:.2f})-----------------------------------")

        elif choice == "2":
            if len(expenses) == 0:
                print("\nNo expenses recorded yet.")
            else:
                print("\n--- Your Expenses ---")
                total = 0.0
                for i in range(len(expenses)):
                    item = expenses[i]
                    print(f"{i}. {item['title']} - {item['amount']:.2f}")
                    total += item["amount"]
                print("---------------------")
                print(f"Total Expense: {total:.2f}")

        elif choice == "3":
            if len(expenses) == 0:
                print("\nNo expenses to delete.")
            else:
                for i in range(len(expenses)):
                    item = expenses[i]
                    print(f"{i}. {item['title']} - {item['amount']:.2f}")

                idx_str = input("Enter expense number to delete : ").strip()
                if idx_str.isdigit():
                    idx = int(idx_str)
                    if idx >= 0 and idx < len(expenses):
                        removed = expenses[idx]
                        del expenses[idx]
                        print(f"-----------------------------------Deleted '{removed['title']}'-----------------------------------")
                    else:
                        print("!!! Invalid expense number")
                else:
                    print("!!! Please enter a valid whole number")

        elif choice == "4":
            print("-----------------------------------Program Terminated-----------------------------------")
            break

        else:
            print("!!! Invalid Choice — enter 1 to 4")


expense_tracker()