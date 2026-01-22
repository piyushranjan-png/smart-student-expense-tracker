import database

print("Expense Tracker Project started")

from expense_service import add_expense, view_expenses
from report_service import monthly_report, category_analysis, export_to_csv

def menu():
    print("\n--- Smart Student Expense Tracker ---")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Monthly Report")
    print("4. Category Analysis")
    print("5. Export to CSV")
    print("6. Exit")

while True:
    menu()
    choice = input("Choose an option: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        month = int(input("Enter month (1-12): "))
        year = int(input("Enter year (YYYY): "))
        monthly_report(month, year)
    elif choice == "4":
        category_analysis()
    elif choice == "5":
        export_to_csv()
    elif choice == "6":
        print("👋 Goodbye!")
        break
    else:
        print("❌ Invalid choice")

