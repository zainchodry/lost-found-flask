import os


class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'auper-secret-key'
    SQLALCHEMY_DATABASE_URI = "sqlite:///lost.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    UPLOAD_FOLDER = os.path.join(os.getcwd(), 'app', 'static', 'uploads')

    