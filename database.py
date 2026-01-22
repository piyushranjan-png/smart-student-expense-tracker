from pymongo import MongoClient
from config import MONGO_URI, DATABASE_NAME, COLLECTION_NAME

client = MongoClient(MONGO_URI)
db = client[DATABASE_NAME]
expense_collection = db[COLLECTION_NAME]

print("✅ MongoDB connected successfully")
