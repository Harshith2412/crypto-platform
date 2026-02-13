"""
Password Hashing Operations
- bcrypt
- Argon2
- PBKDF2
"""

import base64
import hashlib
import bcrypt
from argon2 import PasswordHasher
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes


class PasswordHashing:
    
    @staticmethod
    def hash_bcrypt(password, rounds=12):
        """Hash password using bcrypt"""
        if isinstance(password, str):
            password = password.encode('utf-8')
        
        salt = bcrypt.gensalt(rounds=rounds)
        hashed = bcrypt.hashpw(password, salt)
        
        return {
            'hash': hashed.decode('utf-8'),
            'algorithm': 'bcrypt',
            'rounds': rounds
        }
    
    @staticmethod
    def verify_bcrypt(password, hashed_password):
        """Verify bcrypt password"""
        if isinstance(password, str):
            password = password.encode('utf-8')
        if isinstance(hashed_password, str):
            hashed_password = hashed_password.encode('utf-8')
        
        return bcrypt.checkpw(password, hashed_password)
    
    @staticmethod
    def hash_argon2(password):
        """Hash password using Argon2"""
        ph = PasswordHasher()
        hashed = ph.hash(password)
        
        return {
            'hash': hashed,
            'algorithm': 'Argon2'
        }
    
    @staticmethod
    def verify_argon2(password, hashed_password):
        """Verify Argon2 password"""
        ph = PasswordHasher()
        try:
            ph.verify(hashed_password, password)
            return True
        except Exception:
            return False
    
    @staticmethod
    def hash_pbkdf2(password, iterations=100000, salt=None):
        """Hash password using PBKDF2-HMAC-SHA256"""
        if isinstance(password, str):
            password = password.encode('utf-8')
        
        if salt is None:
            import os
            salt = os.urandom(32)
        elif isinstance(salt, str):
            salt = salt.encode('utf-8')
        
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=iterations
        )
        
        key = kdf.derive(password)
        
        return {
            'hash': base64.b64encode(key).decode('utf-8'),
            'salt': base64.b64encode(salt).decode('utf-8'),
            'iterations': iterations,
            'algorithm': 'PBKDF2-HMAC-SHA256'
        }
    
    @staticmethod
    def verify_pbkdf2(password, hash_b64, salt_b64, iterations=100000):
        """Verify PBKDF2 password"""
        if isinstance(password, str):
            password = password.encode('utf-8')
        
        salt = base64.b64decode(salt_b64)
        expected_hash = base64.b64decode(hash_b64)
        
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=iterations
        )
        
        try:
            kdf.verify(password, expected_hash)
            return True
        except Exception:
            return False