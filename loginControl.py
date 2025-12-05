# loginControl.py
from Usermodel import User

class loginControl:
    def __init__(self):
        pass

    def authenticate(self, username: str, password: str) -> bool:
        return User.authenticate(username, password)
