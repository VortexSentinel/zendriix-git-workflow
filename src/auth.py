"""
User Authentication Module
"""

class AuthenticationService:
    def __init__(self):
        self.users = {}
    
    def register_user(self, username, password):
        """Register a new user"""
        self.users[username] = password
        return True
    
    def authenticate(self, username, password):
        """Authenticate user credentials"""
        return self.users.get(username) == password
