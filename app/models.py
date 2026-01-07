from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from app import login_manager

# Mock Database (In real world: PostgreSQL/SQLAlchemy)
# Passwords are pre-hashed for security simulation
users_db = {
    "admin": {"password": generate_password_hash("admin123"), "role": "admin"},
    "user": {"password": generate_password_hash("user123"), "role": "user"}
}

@login_manager.user_loader
def load_user(user_id):
    """Flask-Login helper to retrieve a user from our 'DB'."""
    if user_id in users_db:
        return User(user_id, users_db[user_id]['role'])
    return None

class User(UserMixin):
    """User Model implementing required Flask-Login methods."""
    def __init__(self, username, role):
        self.id = username
        self.role = role

    @staticmethod
    def get(username):
        user_data = users_db.get(username)
        if user_data:
            return User(username, user_data['role'])
        return None

    @staticmethod
    def verify_password(username, password):
        user_data = users_db.get(username)
        if user_data and check_password_hash(user_data['password'], password):
            return True
        return False
    
    # ... purana user code waisa hi rahega ...

# Temporary Database for Members (RAM mein store hoga)
members_list = []