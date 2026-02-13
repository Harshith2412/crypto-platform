"""
Symmetric Encryption Operations
- AES-256-GCM
- ChaCha20-Poly1305
"""

import os
import base64
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305


class SymmetricCrypto:
    
    @staticmethod
    def generate_key(algorithm='aes256'):
        """Generate a random key for symmetric encryption"""
        if algorithm == 'aes256':
            return AESGCM.generate_key(bit_length=256)
        elif algorithm == 'chacha20':
            return ChaCha20Poly1305.generate_key()
        else:
            raise ValueError("Unsupported algorithm")
    
    @staticmethod
    def encrypt_aes_gcm(plaintext, key=None):
        """Encrypt using AES-256-GCM"""
        if key is None:
            key = AESGCM.generate_key(bit_length=256)
        
        aesgcm = AESGCM(key)
        nonce = os.urandom(12)  # 96-bit nonce for GCM
        
        if isinstance(plaintext, str):
            plaintext = plaintext.encode('utf-8')
        
        ciphertext = aesgcm.encrypt(nonce, plaintext, None)
        
        return {
            'ciphertext': base64.b64encode(ciphertext).decode('utf-8'),
            'key': base64.b64encode(key).decode('utf-8'),
            'nonce': base64.b64encode(nonce).decode('utf-8'),
            'algorithm': 'AES-256-GCM'
        }
    
    @staticmethod
    def decrypt_aes_gcm(ciphertext_b64, key_b64, nonce_b64):
        """Decrypt using AES-256-GCM"""
        key = base64.b64decode(key_b64)
        nonce = base64.b64decode(nonce_b64)
        ciphertext = base64.b64decode(ciphertext_b64)
        
        aesgcm = AESGCM(key)
        plaintext = aesgcm.decrypt(nonce, ciphertext, None)
        
        return plaintext.decode('utf-8')
    
    @staticmethod
    def encrypt_chacha20_poly1305(plaintext, key=None):
        """Encrypt using ChaCha20-Poly1305"""
        if key is None:
            key = ChaCha20Poly1305.generate_key()
        
        chacha = ChaCha20Poly1305(key)
        nonce = os.urandom(12)  # 96-bit nonce
        
        if isinstance(plaintext, str):
            plaintext = plaintext.encode('utf-8')
        
        ciphertext = chacha.encrypt(nonce, plaintext, None)
        
        return {
            'ciphertext': base64.b64encode(ciphertext).decode('utf-8'),
            'key': base64.b64encode(key).decode('utf-8'),
            'nonce': base64.b64encode(nonce).decode('utf-8'),
            'algorithm': 'ChaCha20-Poly1305'
        }
    
    @staticmethod
    def decrypt_chacha20_poly1305(ciphertext_b64, key_b64, nonce_b64):
        """Decrypt using ChaCha20-Poly1305"""
        key = base64.b64decode(key_b64)
        nonce = base64.b64decode(nonce_b64)
        ciphertext = base64.b64decode(ciphertext_b64)
        
        chacha = ChaCha20Poly1305(key)
        plaintext = chacha.decrypt(nonce, ciphertext, None)
        
        return plaintext.decode('utf-8')