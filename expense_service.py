from database import expense_collection
from datetime import datetime

def add_expense():
    title = input("Enter expense title: ")
    category = input("Enter category (food/travel/rent/books): ")
    amount = float(input("Enter amount: "))

    expense = {
        "title": title,
        "category": category,
        "amount": amount,
        "date": datetime.now()
    }

    expense_collection.insert_one(expense)
    print("✅ Expense added successfully")


def view_expenses():
    expenses = expense_collection.find()

    print("\n📋 All Expenses:")
    for e in expenses:
        print(
            f"{e['title']} | {e['category']} | ₹{e['amount']} | {e['date'].strftime('%Y-%m-%d')}"
        )
