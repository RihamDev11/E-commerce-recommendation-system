
from pymongo import MongoClient

class MongoDB:
    def __init__(self):
        self.client = MongoClient("mongodb://127.0.0.1:27018")
        self.db = self.client["graphshop"]

    def test_connection(self):
        try:
            self.client.admin.command("ping")
            print("MongoDB connection successful!")
            return True
        except Exception as error:
            print("Connection failed:", error)
            return False

    def get_collection(self, collection_name):
        return self.db[collection_name]

    def close(self):
        self.client.close()


if __name__ == "__main__":
    mongodb = MongoDB()
    mongodb.test_connection()
    mongodb.close()
