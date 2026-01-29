from pymongo import MongoClient
from config import MONGO_URI, DATABASE_NAME, BOOKINGS_COLLECTION

client = MongoClient(MONGO_URI)
db = client[DATABASE_NAME]

bookings_col = db[BOOKINGS_COLLECTION]
