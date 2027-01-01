import csv 
import os
from datetime import datetime

FILE="expenses.csv"

def add_expense():
    amount=input("Enter amount: ")   
    category=input("Enter category (food/travel/etc): ") 
    note=input("Enter note: ")
    date=str(datetime.now().date())   
 
    with open(FILE,"a",newline="") as f: 
        writer=csv.writer(f)
        writer.writerow([amount,category,note,date]) 

    print("Expense added")

def view_expenses():
    if not os.path.exists(FILE):
        print("No expenses found")
        return
 
    with open(FILE,"r") as f:
        reader=csv.reader(f) 
        for row in reader:
            print("Amount:",row[0],"Category:",row[1],"Note:",row[2],"Date:",row[3])

def total_expense(): 
    total=0

    if not os.path.exists(FILE):
        print("No data") 
        return 

    with open(FILE,"r") as f:
        reader=csv.reader(f)
        for row in reader:
            total+=float(row[0])
 
    print("Total expense:",total)

while True:

    print("\n1 Add Expense")
    print("2 View Expenses")
    print("3 Total Expense")
    print("4 Exit") 

    ch=input("Enter choice: ")
 
    if ch=="1":
        add_expense()

    elif ch=="2":
        view_expenses()

    elif ch=="3":
        total_expense()

    elif ch=="4":
        break

    else:
        print("Invalid")
