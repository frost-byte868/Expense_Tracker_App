from datetime import datetime


def expense_tracker():
    expenses = []
    print("\n-----------------------------------Welcome to the Expense Tracker-----------------------------------")

    while True:
        choice = input(
            "\n1. Add Expense\n"
            "2. View All Expenses & Breakdown\n"
            "3. Update an Expense\n"
            "4. Delete an Expense\n"
            "5. Exit\n"
            "Enter Your Choice : "
        ).strip()

        if choice == "1":
            title = input("Enter expense title (e.g., Lunch, Bus fare) : ").strip()
            if title == "":
                print("Title cannot be empty.")
                continue

            category = input("Enter category (e.g., Food, Travel, Bills, General) : ").strip()
            if category == "":
                category = "General"

            today_str = datetime.now().strftime("%Y-%m-%d")
            while True:
                date_str = input(f"Enter date YYYY-MM-DD (press Enter for today {today_str}) : ").strip()
                if date_str == "":
                    date_str = today_str
                    break
                try:
                    datetime.strptime(date_str, "%Y-%m-%d")
                    break
                except ValueError:
                    print("Invalid date. Use YYYY-MM-DD format (e.g., 2026-12-17).")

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

            expenses.append({
                "title": title,
                "category": category,
                "date": date_str,
                "amount": amount,
            })
            print(f"-----------------------------------Added '{title}' [{category}] on {date_str} ({amount:.2f})-----------------------------------")

        elif choice == "2":
            if len(expenses) == 0:
                print("\nNo expenses recorded yet.")
            else:
                print("\n--- Your Expenses ---")
                total = 0.0
                category_totals = {}
                for i in range(len(expenses)):
                    item = expenses[i]
                    print(f"{i}. [{item['date']}] {item['title']} [{item['category']}] - {item['amount']:.2f}")
                    total += item["amount"]
                    cat = item["category"]
                    if cat in category_totals:
                        category_totals[cat] += item["amount"]
                    else:
                        category_totals[cat] = item["amount"]

                print("\n--- Category Breakdown ---")
                for cat in category_totals:
                    print(f"{cat}: {category_totals[cat]:.2f}")

                print("---------------------")
                print(f"Total Expense: {total:.2f}")

        elif choice == "3":
            if len(expenses) == 0:
                print("\nNo expenses to update.")
            else:
                for i in range(len(expenses)):
                    item = expenses[i]
                    print(f"{i}. [{item['date']}] {item['title']} [{item['category']}] - {item['amount']:.2f}")

                idx_str = input("Enter expense number to update : ").strip()
                if idx_str.isdigit():
                    idx = int(idx_str)
                    if idx >= 0 and idx < len(expenses):
                        item = expenses[idx]
                        new_title = input(f"Enter new title (press Enter to keep '{item['title']}') : ").strip()
                        if new_title != "":
                            item["title"] = new_title

                        new_category = input(f"Enter new category (press Enter to keep '{item['category']}') : ").strip()
                        if new_category != "":
                            item["category"] = new_category

                        while True:
                            new_date_str = input(f"Enter new date YYYY-MM-DD (press Enter to keep {item['date']}) : ").strip()
                            if new_date_str == "":
                                break
                            try:
                                datetime.strptime(new_date_str, "%Y-%m-%d")
                                item["date"] = new_date_str
                                break
                            except ValueError:
                                print("Invalid date. Use YYYY-MM-DD format (e.g., 2026-12-17).")

                        while True:
                            new_amount_str = input(f"Enter new amount (press Enter to keep {item['amount']:.2f}) : ").strip()
                            if new_amount_str == "":
                                break
                            try:
                                new_amount = float(new_amount_str)
                                if new_amount <= 0:
                                    print("Amount must be greater than 0. Try again.")
                                    continue
                                item["amount"] = new_amount
                                break
                            except ValueError:
                                print("Invalid amount. Please enter a number (e.g., 50 or 12.75).")

                        print(f"-----------------------------------Updated '{item['title']}' [{item['category']}] on {item['date']} ({item['amount']:.2f})-----------------------------------")
                    else:
                        print("!!! Invalid expense number")
                else:
                    print("!!! Please enter a valid whole number")

        elif choice == "4":
            if len(expenses) == 0:
                print("\nNo expenses to delete.")
            else:
                for i in range(len(expenses)):
                    item = expenses[i]
                    print(f"{i}. [{item['date']}] {item['title']} [{item['category']}] - {item['amount']:.2f}")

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

        elif choice == "5":
            print("-----------------------------------Program Terminated-----------------------------------")
            break

        else:
            print("!!! Invalid Choice — enter 1 to 5")


expense_tracker()