# notebook/connect.py
from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()
MONGO_URI = os.getenv('MONGODB_URI')
DB_NAME = os.getenv('MONGODB_NAME')

client = MongoClient(MONGO_URI)
db = client[DB_NAME]

if __name__ == '__main__':
    print('Conectado a MongoDB Localhost', DB_NAME)
    print('Colecciones existentes:', db.list_collection_names())