# Configuration avec secrets exposés (vulnérabilités intentionnelles)

# Vulnérabilité: Secrets hardcodés
SECRET_KEY = 'super_secret_key_123_never_change_this'
DATABASE_URL = 'sqlite:///database.db'
DATABASE_PASSWORD = 'admin123'  # Mot de passe faible hardcodé

# Vulnérabilité: Clés API exposées
API_KEYS = {
    'stripe': 'sk_test_1234567890abcdef1234567890abcdef',
    'aws': 'AKIA1234567890ABCDEF',
    'google': 'AIzaSyD1234567890abcdef1234567890abcdef',
    'github': 'ghp_1234567890abcdef1234567890abcdef123456'
}

# Vulnérabilité: Credentials de base de données
DB_CONFIG = {
    'host': 'localhost',
    'port': 5432,
    'username': 'admin',
    'password': 'password123',  # Mot de passe faible
    'database': 'archive_app'
}

# Vulnérabilité: Tokens JWT avec secret faible
JWT_SECRET = '12345'  # Secret très faible
JWT_ALGORITHM = 'HS256'

# Vulnérabilité: Configuration email avec credentials
EMAIL_CONFIG = {
    'smtp_server': 'smtp.gmail.com',
    'smtp_port': 587,
    'username': 'admin@archiveapp.com',
    'password': 'MySecretPassword123!'  # Mot de passe exposé
}

# Vulnérabilité: Clés de chiffrement exposées
ENCRYPTION_KEY = b'this_is_a_very_secret_key_32_byte'  # 32 bytes pour AES-256
SALT = b'static_salt_not_random'  # Salt statique

# Vulnérabilité: Configuration de debug
DEBUG = True  # Debug activé en production
TESTING = False

# Vulnérabilité: URLs et endpoints sensibles
ADMIN_ENDPOINTS = {
    'admin_panel': '/admin/secret/panel',
    'debug_info': '/debug/info',
    'user_data': '/api/v1/users/dump'
}

# Vulnérabilité: Configuration de sécurité faible
SECURITY_CONFIG = {
    'password_min_length': 1,  # Longueur minimale très faible
    'max_login_attempts': 1000,  # Pas de limitation effective
    'session_timeout': 999999,  # Session très longue
    'allow_weak_passwords': True
}