# Usermodel.py
from database import get_db

class User:
    def __init__(self, username: str, password: str):
        self.username = username
        self.password = password
        self.db = get_db()
        self.collection = self.db["users"]

    def save(self):
        # con esto verifica si el usuario ya existe
        existing = self.collection.find_one({"username": self.username})
        if existing:
            return False
        # Inserta el nuevo usuario
        self.collection.insert_one({
            "username": self.username,
            "password": self.password
        })
        return True

    @staticmethod
    def authenticate(username: str, password: str):
        db = get_db()
        collection = db["users"]
        user = collection.find_one({"username": username, "password": password})
        return user is not None
