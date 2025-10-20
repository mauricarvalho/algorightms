class User:
    def __init__(self, id, username, passsword):
        self.id = id
        self.username = username
        self.password = passsword

    def get_info(self):
        return f"Username: {self.username}, ID: {self.id}"
    
class Session:
    def __init__(self, user):
        self.user = user
        self.active = True

    def end_session(self):
        self.active = False
        return f"Session for {self.user.username} ended."