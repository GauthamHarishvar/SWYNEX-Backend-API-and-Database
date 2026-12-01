import os
from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.collection import Collection
from pymongo.errors import PyMongoError

load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
DATABASE_NAME = os.getenv("DATABASE_NAME", "campusfix")

client = MongoClient(MONGODB_URI, serverSelectionTimeoutMS=3000)
database = client[DATABASE_NAME]


def get_issues_collection() -> Collection:
    return database["issues"]


def check_database_connection() -> bool:
    try:
        client.admin.command("ping")
        return True
    except PyMongoError:
        return False
