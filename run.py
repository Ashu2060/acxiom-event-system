import os
from app import create_app

# Default to development if not specified
env_config = os.environ.get('FLASK_ENV', 'dev')
app = create_app(env_config)

if __name__ == "__main__":
    # In a real enterprise setup, this would be served by Gunicorn or uWSGI
    app.run(host='0.0.0.0', port=5000)