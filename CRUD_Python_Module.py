
# CS 340 Project One
# Taylor LaDuke
# CRUD Python Module
# Austin Animal Center (AAC) Database

from pymongo import MongoClient
from pymongo.errors import PyMongoError


class AnimalShelter:
    """CRUD operations for the AAC animal collection in MongoDB."""

    def __init__(self, username, password):
        """Initialize an authenticated MongoDB connection."""

        # MongoDB connection settings
        HOST = "localhost"
        PORT = 27017
        DB = "aac"
        COL = "animals"

        # Initialize the MongoDB connection
        self.client = MongoClient(
            host=HOST,
            port=PORT,
            username=username,
            password=password,
            authSource="admin",
            serverSelectionTimeoutMS=5000
        )

        # Select the database and collection
        self.database = self.client[DB]
        self.collection = self.database[COL]

    # CREATE: Insert a new document into MongoDB
    def create(self, data):
        """Return True if a document is successfully inserted."""
        try:
            if not isinstance(data, dict) or not data:
                return False

            result = self.collection.insert_one(data)
            return result.acknowledged

        except PyMongoError as e:
            print("Error creating document:", e)
            return False

    # READ: Find documents matching the search criteria
    def read(self, query):
        """Return matching documents as a list."""
        try:
            if not isinstance(query, dict):
                return []

            # Convert the MongoDB cursor into a list
            results = self.collection.find(query)
            return list(results)

        except PyMongoError as e:
            print("Error reading documents:", e)
            return []

    # UPDATE: Modify documents matching the search criteria
    def update(self, query, data):
        """Return the number of documents modified."""
        try:
            if not isinstance(query, dict) or not query:
                return 0

            if not isinstance(data, dict) or not data:
                return 0

            # Update matching documents using the $set operator
            result = self.collection.update_many(
                query, {"$set": data}
            )

            return result.modified_count

        except PyMongoError as e:
            print("Error updating documents:", e)
            return 0

    # DELETE: Remove documents matching the search criteria
    def delete(self, query):
        """Return the number of documents deleted."""
        try:
            if not isinstance(query, dict) or not query:
                return 0

            # Delete matching documents
            result = self.collection.delete_many(query)
            return result.deleted_count

        except PyMongoError as e:
            print("Error deleting documents:", e)
            return 0
