from flask import Flask
from config import Config
from app.extenshions import db, login_manager, migrate
from app.models import User, Item
from flask_login import current_user
from datetime import datetime
import os


def create_app():
    # Initialize Flask app
    app = Flask(__name__, template_folder=os.path.abspath('templates'))
    app.config.from_object(Config)

    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)

    # Create upload folder if not exists
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    # Register blueprints
    from app.routes import main
    app.register_blueprint(main)

    # User loader for Flask-Login
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # Make current_user available in all templates
    @app.context_processor
    def inject_user():
        return dict(current_user=current_user)

    # Database setup & seed test data
    with app.app_context():
        db.create_all()



    return app
