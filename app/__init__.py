import logging
from flask import Flask
from flask_login import LoginManager
from app.config import config_dict


# Initialize extensions globally, but bind to app later
login_manager = LoginManager()
login_manager.login_view = 'auth.login' # Redirect here if unauthorized
login_manager.login_message_category = 'info' # Bootstrap class for flash message

def create_app(config_key='dev'):
    """Application Factory Pattern to create Flask instance."""
    app = Flask(__name__)
    app.config.from_object(config_dict[config_key])

    # Initialize Extensions
    login_manager.init_app(app)

    # Configure Logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s | %(levelname)s | %(module)s | %(message)s'
    )
    logger = logging.getLogger(__name__)
    logger.info(f"Acxiom EMS starting in {config_key} mode...")

    # Register Blueprints
    from app.auth.routes import auth
    from app.main.routes import main
    
    app.register_blueprint(auth)
    app.register_blueprint(main)

    return app