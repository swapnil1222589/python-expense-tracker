# 💰 Python Expense Tracker
 
> A lightweight command-line expense tracker built with Python for recording, reviewing, and calculating daily spending.   

The **Python Expense Tracker** is a simple CLI application that helps users maintain a basic personal expense log using a CSV file for local data storage. 

It is designed as a beginner-friendly Python project demonstrating file handling, CSV operations, functions, user input, loops, and date/time handling. 
  
## ✨ Features 
  
* ➕ **Add Expense** — Record an amount, category, note, and date. 
* 📋 **View Expense History** — Display previously recorded expenses. 
* 🧮 **Calculate Total Spending** — Calculate the total amount stored in the expense file.  
* 💾 **CSV Storage** — Persist expense records locally in `expenses.csv`.  
* 📅 **Automatic Date** — Use the current date when a new expense is added.  
* 🖥️ **CLI Interface** — Interact with the application directly from the terminal.  
* 🔄 **Menu-Based Navigation** — Continue adding, viewing, and calculating expenses until exits. 
 
## 🖥️ Application Menus 
   
When the application starts:
  
```text
1 Add Expense
2 View Expenses
3 Total Expense
4 Exit
```` 

Choose an option by entering the corresponding number.

## 🔄 How It Works

### 1. Add an Expense

The application asks for:

```text
Amount
Category
Note
```

The current date is automatically added and the record is stored in the CSV file.

Example:

```text
Amount: 250
Category: food
Note: Dinner
Date: 2026-09-30
```

### 2. View Expenses 

The application reads `expenses.csv` and displays each saved expense with its:

* Amount
* Category
* Note
* Date

### 3. Total Expense

The application reads all stored expense amounts and calculates the total spending.

Example:

```text
Total expense: 1250.0
```

## 🛠️ Technologies Used

| Technology | Purpose                          |
| ---------- | -------------------------------- |
| Python     | Application logic                |
| CSV module | Expense data storage and reading |
| datetime   | Automatic expense date           |
| os         | File existence checking          |

## 📂 Project Structure

```text
python-expense-tracker/
├── main.py          # Main CLI application
├── expenses.csv     # Local expense data storage
└── README.md        # Project documentation
```

## 🚀 Getting Started

### Prerequisites

Install:

* Python 3.x
* Git

Verify Python:

```bash
python --version
```

### Clone the Repository

```bash
git clone https://github.com/swapnil1222589/python-expense-tracker.git
cd python-expense-tracker
```

### Run the Application

```bash
python main.py
```

## 💡 Example Session

```text
1 Add Expense
2 View Expenses
3 Total Expense
4 Exit

Enter choice: 1

Enter amount: 500
Enter category (food/travel/etc): travel
Enter note: Bus ticket

Expense added
```

Then select:

```text
Enter choice: 2
```

to view your saved expenses.

Select:

```text
Enter choice: 3
```

to calculate your total spending.

## 📄 CSV Format

Expenses are stored in this format:

```text
amount,category,note,date
```

Example:

```csv
500,travel,Bus ticket,2026-09-30
250,food,Dinner,2026-09-30
```

## 🎯 Learning Outcomes

This project demonstrates practical Python fundamentals:

* Functions
* `while` loops
* Conditional statements
* User input
* File handling
* CSV reading and writing
* Type conversion with `float()`
* Date handling
* File existence checking

## 🔮 Future Improvements

Possible upgrades include:

* Expense deletion and editing
* Category-wise spending summaries
* Monthly expense reports
* Budget limits and alerts
* Search and filtering
* Expense charts and visualizations
* SQLite database support
* GUI using Tkinter
* Web version using Flask or Streamlit
* PDF report generation
* Better input validation

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Make your changes.
4. Commit your changes.
5. Open a pull request.

## 📄 License

Add an open-source license such as MIT to define how others may use and modify the project.

## 👨‍💻 Author

**Swapnil Ghuge**

GitHub: https://github.com/swapnil1222589

---

⭐ If you find this project useful, consider starring the repository!
