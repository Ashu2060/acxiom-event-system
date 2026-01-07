from functools import wraps
from flask import abort
from flask_login import current_user

def admin_required(f):
    """Decorator to restrict access to Admin users only."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != 'admin':
            # Returns 403 Forbidden HTTP status
            abort(403)
        return f(*args, **kwargs)
    return decorated_function