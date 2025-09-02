from services.auth import authenticate

class AppState:
    def __init__(self):
        self.current_user = None

    def login(self, username, password):
        if authenticate(username, password):
            self.current_user = {"username": username}
            return True
        return False

    def logout(self):
        self.current_user = None
