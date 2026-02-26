"""Flask application factory and database setup.

This module exposes a configurable app factory used both by the
development entrypoint and the pytest suite. It also wires up
SQLAlchemy and Flask-Login.
"""

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from os import path, environ
from flask_login import LoginManager
import secrets

db = SQLAlchemy()
DB_NAME = "database.db"


def create_app(test_config: dict | None = None):
    """Factory to create and configure the Flask application.

    test_config: optional dict to override settings in tests (or other callers).
    """
    app = Flask(__name__)

    # Securely load SECRET_KEY from environment, fallback to random value
    # This key is used for session management and cryptographic operations.
    # Set SECRET_KEY in your environment for production security.
    app.config['SECRET_KEY'] = environ.get('SECRET_KEY') or secrets.token_urlsafe(32)

    # Load DB URI from environment, fallback to SQLite file
    # Set DATABASE_URI in your environment to use a different database (e.g., PostgreSQL).
    app.config['SQLALCHEMY_DATABASE_URI'] = environ.get('DATABASE_URI') or f'sqlite:///{DB_NAME}'

    if test_config:
        app.config.update(test_config)

    # Bind SQLAlchemy instance to this app
    db.init_app(app)

    # Import and register blueprints
    from .views import views
    from .auth import auth

    app.register_blueprint(views, url_prefix='/')
    app.register_blueprint(auth, url_prefix='/')

    # Ensure models are imported before creating tables
    from .models import User, Note

    # Create DB tables within app context
    with app.app_context():
        db.create_all()

    # Configure flask-login
    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(id):
        return User.query.get(int(id))

    return app


def create_database(app):
    """Create the on-disk database file if it doesn't exist.

    Note: this helper is intended for local development and is not used by tests,
    which will typically use an in-memory SQLite DB.
    """
    db_path = path.join(path.dirname(__file__), DB_NAME)
    if not path.exists(db_path):
        with app.app_context():
            db.create_all()
        print('Created Database!')
