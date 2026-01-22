from database import expense_collection
from collections import defaultdict
import csv

def monthly_report(month, year):
    total = 0
    expenses = expense_collection.find()

    for e in expenses:
        if e["date"].month == month and e["date"].year == year:
            total += e["amount"]

    print(f"\n📅 Total expense for {month}/{year}: ₹{total}")


def category_analysis():
    category_totals = defaultdict(float)
    expenses = expense_collection.find()

    for e in expenses:
        category_totals[e["category"]] += e["amount"]

    print("\n📊 Category-wise Spending:")
    for category, amount in category_totals.items():
        print(f"{category}: ₹{amount}")

    if category_totals:
        highest = max(category_totals, key=category_totals.get)
        print(f"\n🔥 Highest spending category: {highest}")


def export_to_csv():
    expenses = expense_collection.find()

    with open("expense_report.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Title", "Category", "Amount", "Date"])

        for e in expenses:
            writer.writerow([
                e["title"],
                e["category"],
                e["amount"],
                e["date"].strftime("%Y-%m-%d")
            ])

    print("\n📁 Data exported to expense_report.csv")
