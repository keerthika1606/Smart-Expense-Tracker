"""
Smart Expense Tracker
A command-line personal finance application built with Python and SQLite.
"""

import sqlite3
import csv
from datetime import datetime, date
from pathlib import Path

DB_PATH = Path(__file__).with_name("expenses.db")
CATEGORIES = ["Food", "Travel", "Shopping", "Bills", "Education", "Health", "Entertainment", "Other"]


class ExpenseTracker:
    def __init__(self, db_path=DB_PATH):
        self.connection = sqlite3.connect(db_path)
        self.connection.row_factory = sqlite3.Row
        self.create_table()

    def create_table(self):
        with self.connection:
            self.connection.execute("""
                CREATE TABLE IF NOT EXISTS expenses (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    amount REAL NOT NULL CHECK(amount > 0),
                    category TEXT NOT NULL,
                    expense_date TEXT NOT NULL,
                    notes TEXT DEFAULT ''
                )
            """)

    def add_expense(self, title, amount, category, expense_date, notes=""):
        with self.connection:
            self.connection.execute(
                """INSERT INTO expenses
                   (title, amount, category, expense_date, notes)
                   VALUES (?, ?, ?, ?, ?)""",
                (title, amount, category, expense_date, notes)
            )

    def get_expenses(self):
        return self.connection.execute(
            "SELECT * FROM expenses ORDER BY expense_date DESC, id DESC"
        ).fetchall()

    def search_expenses(self, keyword):
        return self.connection.execute(
            """SELECT * FROM expenses
               WHERE title LIKE ? OR category LIKE ? OR notes LIKE ?
               ORDER BY expense_date DESC""",
            (f"%{keyword}%", f"%{keyword}%", f"%{keyword}%")
        ).fetchall()

    def update_expense(self, expense_id, title, amount, category, expense_date, notes):
        with self.connection:
            cursor = self.connection.execute(
                """UPDATE expenses
                   SET title=?, amount=?, category=?, expense_date=?, notes=?
                   WHERE id=?""",
                (title, amount, category, expense_date, notes, expense_id)
            )
        return cursor.rowcount > 0

    def delete_expense(self, expense_id):
        with self.connection:
            cursor = self.connection.execute(
                "DELETE FROM expenses WHERE id=?", (expense_id,)
            )
        return cursor.rowcount > 0

    def monthly_summary(self, year_month):
        return self.connection.execute(
            """SELECT category, SUM(amount) AS total, COUNT(*) AS count
               FROM expenses
               WHERE substr(expense_date, 1, 7)=?
               GROUP BY category ORDER BY total DESC""",
            (year_month,)
        ).fetchall()

    def total_spending(self):
        row = self.connection.execute(
            "SELECT COALESCE(SUM(amount), 0) AS total FROM expenses"
        ).fetchone()
        return row["total"]

    def export_csv(self, filename="expenses_export.csv"):
        rows = self.get_expenses()
        if not rows:
            return False
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Title", "Amount", "Category", "Date", "Notes"])
            for row in rows:
                writer.writerow([
                    row["id"], row["title"], f'{row["amount"]:.2f}',
                    row["category"], row["expense_date"], row["notes"]
                ])
        return True

    def close(self):
        self.connection.close()


def read_date(prompt, default_today=False):
    default = date.today().isoformat()
    while True:
        value = input(f"{prompt} [{default if default_today else 'YYYY-MM-DD'}]: ").strip()
        if not value and default_today:
            return default
        try:
            return datetime.strptime(value, "%Y-%m-%d").date().isoformat()
        except ValueError:
            print("Enter a valid date in YYYY-MM-DD format.")


def read_amount(prompt="Amount (₹): "):
    while True:
        try:
            amount = float(input(prompt).strip())
            if amount > 0:
                return round(amount, 2)
            print("Amount must be greater than zero.")
        except ValueError:
            print("Enter a valid number.")


def choose_category():
    print("\nCategories:")
    for index, category in enumerate(CATEGORIES, start=1):
        print(f"  {index}. {category}")
    while True:
        try:
            choice = int(input("Choose category: "))
            if 1 <= choice <= len(CATEGORIES):
                return CATEGORIES[choice - 1]
        except ValueError:
            pass
        print("Choose a valid category number.")


def print_expenses(rows):
    if not rows:
        print("\nNo expenses found.")
        return
    print("\n" + "-" * 83)
    print(f"{'ID':<5}{'Date':<13}{'Title':<24}{'Category':<18}{'Amount (₹)':>12}")
    print("-" * 83)
    for row in rows:
        print(f"{row['id']:<5}{row['expense_date']:<13}{row['title'][:22]:<24}"
              f"{row['category']:<18}{row['amount']:>12.2f}")
    print("-" * 83)


def add_flow(tracker):
    print("\n--- Add Expense ---")
    title = input("Expense title: ").strip()
    if not title:
        print("Title cannot be empty.")
        return
    amount = read_amount()
    category = choose_category()
    expense_date = read_date("Date", default_today=True)
    notes = input("Notes (optional): ").strip()
    tracker.add_expense(title, amount, category, expense_date, notes)
    print("Expense saved successfully.")


def update_flow(tracker):
    print_expenses(tracker.get_expenses())
    try:
        expense_id = int(input("\nEnter expense ID to update: "))
    except ValueError:
        print("Invalid ID.")
        return
    title = input("New title: ").strip()
    if not title:
        print("Title cannot be empty.")
        return
    amount = read_amount()
    category = choose_category()
    expense_date = read_date("New date")
    notes = input("New notes: ").strip()
    if tracker.update_expense(expense_id, title, amount, category, expense_date, notes):
        print("Expense updated successfully.")
    else:
        print("No expense found with that ID.")


def summary_flow(tracker):
    month = input("Enter month (YYYY-MM), or press Enter for current month: ").strip()
    if not month:
        month = date.today().strftime("%Y-%m")
    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Use YYYY-MM format.")
        return
    rows = tracker.monthly_summary(month)
    print(f"\n--- Spending Summary: {month} ---")
    if not rows:
        print("No expenses recorded for this month.")
        return
    total = sum(row["total"] for row in rows)
    for row in rows:
        print(f"{row['category']:<20} ₹{row['total']:>10.2f}  ({row['count']} transactions)")
    print("-" * 48)
    print(f"{'TOTAL':<20} ₹{total:>10.2f}")


def main():
    tracker = ExpenseTracker()
    menu = """
========== SMART EXPENSE TRACKER ==========
1. Add expense
2. View all expenses
3. Search expenses
4. Update an expense
5. Delete an expense
6. Monthly spending summary
7. Export expenses to CSV
8. View overall spending
0. Exit
===========================================
"""
    try:
        while True:
            print(menu)
            choice = input("Select an option: ").strip()

            if choice == "1":
                add_flow(tracker)
            elif choice == "2":
                print_expenses(tracker.get_expenses())
            elif choice == "3":
                keyword = input("Search title/category/notes: ").strip()
                print_expenses(tracker.search_expenses(keyword))
            elif choice == "4":
                update_flow(tracker)
            elif choice == "5":
                try:
                    expense_id = int(input("Enter expense ID to delete: "))
                    confirm = input("Confirm deletion? (y/n): ").lower()
                    if confirm == "y":
                        print("Deleted." if tracker.delete_expense(expense_id)
                              else "No expense found with that ID.")
                except ValueError:
                    print("Enter a valid ID.")
            elif choice == "6":
                summary_flow(tracker)
            elif choice == "7":
                filename = input("CSV filename [expenses_export.csv]: ").strip()
                if not filename:
                    filename = "expenses_export.csv"
                if not filename.lower().endswith(".csv"):
                    filename += ".csv"
                print("CSV exported successfully." if tracker.export_csv(filename)
                      else "No expenses available to export.")
            elif choice == "8":
                print(f"Overall spending: ₹{tracker.total_spending():.2f}")
            elif choice == "0":
                print("Thank you for using Smart Expense Tracker.")
                break
            else:
                print("Invalid option. Select a number from the menu.")
    finally:
        tracker.close()


if __name__ == "__main__":
    main()
