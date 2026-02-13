import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    

    TLS_ENABLED = True
    CERT_FILE = 'certs/cert.pem'
    KEY_FILE = 'certs/key.pem'
    

    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Strict'
    

    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  