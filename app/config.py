import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev_key_cambiar_12345')
    
    # MySQL XAMPP
    SQLALCHEMY_DATABASE_URI = (
        f"mysql+pymysql://{os.getenv('DB_USER', 'root')}:{os.getenv('DB_PASSWORD', '')}"
        f"@{os.getenv('DB_HOST', 'localhost')}:{os.getenv('DB_PORT', '3306')}"
        f"/{os.getenv('DB_NAME', 'ventas_cyp_p')}?charset=utf8mb4"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Flask-AppBuilder
    FAB_API_SWAGGER_UI = True
    AUTH_TYPE = 1  # Database auth
    AUTH_ROLE_ADMIN = 'Admin'
    AUTH_ROLE_PUBLIC = 'Public'
    AUTH_USER_REGISTRATION = False
    
    # Google Gemini
    GEMINI_API_KEY = os.getenv('GEMINI_API_KEY', 'tu_api_key_aqui')
    
    # Uploads
    UPLOAD_FOLDER = 'app/static/uploads'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024
    
    # Babel (requerido por FAB) - ESTRUCTURA CORRECTA CON BANDERAS
    BABEL_DEFAULT_LOCALE = 'es'
    BABEL_DEFAULT_TIMEZONE = 'America/La_Paz'
    LANGUAGES = {
        'es': {'flag': 'es', 'name': 'Español'},
        'en': {'flag': 'gb', 'name': 'English'}
    }