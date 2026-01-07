import os

class Config:
    """Base configuration settings."""
    # In production, this should be pulled from secure environment variables (e.g., AWS Secrets Manager)
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'acxiom-enterprise-hardened-key-9988'
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    WTF_CSRF_ENABLED = True

class DevelopmentConfig(Config):
    DEBUG = True
    ENV = 'development'

class ProductionConfig(Config):
    DEBUG = False
    ENV = 'production'
    SESSION_COOKIE_SECURE = True  # Requires HTTPS

# Dictionary to map environment names to config objects
config_dict = {
    'dev': DevelopmentConfig,
    'prod': ProductionConfig
}