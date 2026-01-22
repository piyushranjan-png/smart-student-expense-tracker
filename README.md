# Smart Student Expense Tracker

A command-line based expense tracker built using **Python** and **MongoDB**.  
This project allows students to record daily expenses, analyze spending habits, and generate useful reports.

---

## 🚀 Features
- Add daily expenses (food, travel, rent, books)
- View all saved expenses
- Generate monthly expense reports
- Category-wise spending analysis
- Identify highest spending category
- Export expense data to CSV
- Persistent storage using MongoDB

---

## 🛠 Tech Stack
- Python
- MongoDB
- PyMongo

---

## 📂 Project Structure
expense_tracker/
│── config.py
│── database.py
│── expense_service.py
│── main.py
│── README.txt
│── report_service.py
│── requirements.txt


---

## ⚙️ How to Run the Project

### 1. Prerequisites
- Python installed
- MongoDB installed and running

### 2. Install dependencies
```bash
pip install pymongo
mongod
python main.py

--- Smart Student Expense Tracker ---
1. Add Expense
2. View Expenses
3. Monthly Report
4. Category Analysis
5. Export to CSV
6. Exit
