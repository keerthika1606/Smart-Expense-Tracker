# 💰 Smart Expense Tracker

Ever wondered where your money goes by the end of the month? This project was built to make tracking everyday expenses a little easier.

**Smart Expense Tracker** is a Python-based application that lets users record their expenses, organize them into categories and keep track of their spending through a simple command-line interface.

Instead of maintaining expense records manually, the application stores everything in an SQLite database, making it easy to access and manage records whenever needed.

## ✨ What can it do?

- **Add Expenses:** Record an expense with its title, amount, category, date and optional notes.
- **View Records:** See all previously recorded expenses in one place.
- **Search Expenses:** Find records using an expense title, category or notes.
- **Edit Records:** Update expense details whenever something changes.
- **Delete Records:** Remove entries that are no longer needed.
- **Monthly Summary:** Check how much was spent in each category during a particular month.
- **Total Spending:** Calculate the overall amount spent.
- **CSV Export:** Export expense records into a CSV file for further use.

## 🛠️ Built With

| Technology | Purpose |
|---|---|
| Python | Application logic |
| SQLite | Storing expense records |
| SQL | Managing database operations |
| CSV | Exporting expense data |

No external Python packages are needed.

## 📂 Project Structure

```text
Smart-Expense-Tracker/
│
├── main.py
├── README.md
└── .gitignore
```

The SQLite database is created automatically when the application is first run.

## ▶️ Getting Started

**1. Clone the repository**

```bash
git clone https://github.com/keerthika1606/Smart-Expense-Tracker.git
```

**2. Open the project folder**

```bash
cd Smart-Expense-Tracker
```

**3. Run the application**

```bash
python main.py
```

That's it! The application will display a menu where you can choose what you want to do.

## 🧠 What I Worked On

While building this project, I worked with:

- Python classes and methods to organize the application.
- SQLite database connectivity and table creation.
- SQL queries for inserting, retrieving, updating and deleting records.
- Input validation and exception handling.
- File handling and CSV export.
- Organizing a project and maintaining it using Git and GitHub.

## 🚀 Future Improvements

Some features I'd like to explore next:

- A graphical interface for easier interaction.
- Visual charts to compare monthly expenses.
- Budget limits and spending alerts.
- More detailed spending reports.

---

**Built with Python and a little curiosity about where all the money goes.** 

GitHub: [@keerthika1606](https://github.com/keerthika1606)