"""
Message Authentication Code (MAC) Operations
- HMAC-SHA256
- CMAC
"""

import base64
import hmac
import hashlib
from cryptography.hazmat.primitives import cmac
from cryptography.hazmat.primitives.ciphers import algorithms


class MACOperations:
    
    @staticmethod
    def generate_hmac_sha256(message, key=None):
        """Generate HMAC-SHA256"""
        if key is None:
            import os
            key = os.urandom(32)
        
        if isinstance(message, str):
            message = message.encode('utf-8')
        if isinstance(key, str):
            key = key.encode('utf-8')
        
        mac = hmac.new(key, message, hashlib.sha256)
        
        return {
            'mac': base64.b64encode(mac.digest()).decode('utf-8'),
            'key': base64.b64encode(key).decode('utf-8'),
            'algorithm': 'HMAC-SHA256'
        }
    
    @staticmethod
    def verify_hmac_sha256(message, mac_b64, key_b64):
        """Verify HMAC-SHA256"""
        if isinstance(message, str):
            message = message.encode('utf-8')
        
        key = base64.b64decode(key_b64)
        expected_mac = base64.b64decode(mac_b64)
        
        computed_mac = hmac.new(key, message, hashlib.sha256).digest()
        
        return hmac.compare_digest(computed_mac, expected_mac)
    
    @staticmethod
    def generate_cmac(message, key=None):
        """Generate CMAC using AES"""
        if key is None:
            import os
            key = os.urandom(32)  # 256-bit key for AES-256
        
        if isinstance(message, str):
            message = message.encode('utf-8')
        if isinstance(key, str):
            key = key.encode('utf-8')
        
        c = cmac.CMAC(algorithms.AES(key))
        c.update(message)
        mac_value = c.finalize()
        
        return {
            'mac': base64.b64encode(mac_value).decode('utf-8'),
            'key': base64.b64encode(key).decode('utf-8'),
            'algorithm': 'CMAC-AES256'
        }
    
    @staticmethod
    def verify_cmac(message, mac_b64, key_b64):
        """Verify CMAC"""
        if isinstance(message, str):
            message = message.encode('utf-8')
        
        key = base64.b64decode(key_b64)
        expected_mac = base64.b64decode(mac_b64)
        
        c = cmac.CMAC(algorithms.AES(key))
        c.update(message)
        
        try:
            c.verify(expected_mac)
            return True
        except Exception:
            return False