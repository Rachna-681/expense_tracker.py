# expense_tracker_no_pandas.py
import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"

def init_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Date", "Category", "Amount", "Description"])

def add_expense():
    date = datetime.now().strftime("%Y-%m-%d")
    category = input("Enter category (Food, Travel, Bills, Shopping, etc.): ").strip()
    while True:
        amt = input("Enter amount: ").strip()
        try:
            amount = float(amt)
            break
        except ValueError:
            print("Invalid amount — enter a number (e.g. 12.50).")
    description = input("Enter description: ").strip()
    with open(FILE_NAME, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([date, category, f"{amount:.2f}", description])
    print("✅ Expense added successfully!")

def read_expenses():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)

def view_expenses():
    rows = read_expenses()
    if not rows:
        print("⚠ No expenses found. Add some first!")
        return
    headers = ["Date", "Category", "Amount", "Description"]
    # compute widths
    cols = {h: [h] for h in headers}
    for r in rows:
        for h in headers:
            cols[h].append(r.get(h, ""))
    widths = {h: max(len(str(x)) for x in cols[h]) for h in headers}
    sep = " | "
    header_line = sep.join(h.ljust(widths[h]) for h in headers)
    print("\n" + header_line)
    print("-" * len(header_line))
    for r in rows:
        line = sep.join(str(r.get(h, "")).ljust(widths[h]) for h in headers)
        print(line)

def summary_report():
    rows = read_expenses()
    if not rows:
        print("⚠ No expenses found. Add some first!")
        return
    total = 0.0
    by_cat = {}
    highest = None
    for r in rows:
        try:
            amt = float(r.get("Amount", "0"))
        except ValueError:
            amt = 0.0
        total += amt
        c = r.get("Category", "Uncategorized")
        by_cat[c] = by_cat.get(c, 0.0) + amt
        if highest is None or amt > highest[0]:
            highest = (amt, r)
    print("\n----- Expense Summary -----")
    print(f"Total Spent: ${total:.2f}")
    print("\nSpending by Category:")
    for c, v in sorted(by_cat.items(), key=lambda x: -x[1]):
        print(f"  {c}: ${v:.2f}")
    print("\nHighest Expense:")
    if highest:
        amt, row = highest
        print(f"  ${amt:.2f} on {row.get('Date','')} — {row.get('Category','')} — {row.get('Description','')}")

def main():
    init_file()
    while True:
        print("\n===== Expense Tracker =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Summary Report")
        print("4. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            summary_report()
        elif choice == "4":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("⚠ Invalid choice! Try again.")

if __name__ == "__main__":
    main()




