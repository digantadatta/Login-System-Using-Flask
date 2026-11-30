"""Application factory for the Flask login system."""
import os
from os import path
from pathlib import Path

from flask import Flask
from flask_login import LoginManager
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()
DB_NAME = "database.db"

# Used only when the SECRET_KEY environment variable is not set. It is fine for
# local development but must not be used in production.
_DEV_SECRET_KEY = 'dev-only-insecure-secret-key'


def create_app():
    """Create and configure the Flask application."""
    app = Flask(__name__)

    secret_key = os.environ.get('SECRET_KEY')
    if not secret_key:
        secret_key = _DEV_SECRET_KEY
        app.logger.warning(
            'SECRET_KEY is not set; using an insecure development key. '
            'Set the SECRET_KEY environment variable in production.')
    app.config['SECRET_KEY'] = secret_key

    # Absolute path so the database always lives in the website/ folder,
    # regardless of the directory the app is started from.
    db_file = Path(app.root_path, DB_NAME).as_posix()
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_file}'
    db.init_app(app)

    from .views import views
    from .auth import auth

    app.register_blueprint(views, url_prefix='/')
    app.register_blueprint(auth, url_prefix='/')

    from .models import User

    create_database(app)

    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(id):
        return db.session.get(User, int(id))

    return app


def create_database(app):
    """Create the SQLite database and tables if they do not exist yet."""
    is_new = not path.exists(path.join(app.root_path, DB_NAME))
    with app.app_context():
        db.create_all()
    if is_new:
        print('Created Database!')
