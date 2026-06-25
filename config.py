import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'clave-super-secreta-cyp-2026'
    
    # Conexión a MySQL en XAMPP
    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:@localhost/ventas_cyp'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Flask-AppBuilder
    FLASK_APP_NAME = "Sistema Ventas CYP"
    FLASK_APP_ICON = "fa fa-cash-register"
    FLASK_APP_THEME = "cosmo"
    
    # Autenticación
    AUTH_TYPE = 1  # Database authentication
    AUTH_ROLE_ADMIN = 'Admin'
    AUTH_ROLE_PUBLIC = 'Public'
    AUTH_USER_REGISTRATION = False