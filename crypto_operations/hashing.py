"""
Hashing Operations
- SHA-256
- SHA-512
- BLAKE3 (optional - requires blake3 package)
"""

import hashlib
import base64

try:
    import blake3
    BLAKE3_AVAILABLE = True
except ImportError:
    BLAKE3_AVAILABLE = False
    print("⚠️  Warning: blake3 module not available. BLAKE3 hashing will be disabled.")
    print("   To enable BLAKE3: Install Rust from https://rustup.rs/ then run: pip install blake3")


class Hashing:
    
    # Make BLAKE3_AVAILABLE accessible as class attribute
    BLAKE3_AVAILABLE = BLAKE3_AVAILABLE
    
    @staticmethod
    def hash_sha256(data):
        """Hash using SHA-256"""
        if isinstance(data, str):
            data = data.encode('utf-8')
        
        hash_obj = hashlib.sha256(data)
        return {
            'hash': hash_obj.hexdigest(),
            'algorithm': 'SHA-256'
        }
    
    @staticmethod
    def hash_sha512(data):
        """Hash using SHA-512 (Alternative to BLAKE3)"""
        if isinstance(data, str):
            data = data.encode('utf-8')
        
        hash_obj = hashlib.sha512(data)
        return {
            'hash': hash_obj.hexdigest(),
            'algorithm': 'SHA-512'
        }
    
    @staticmethod
    def hash_blake3(data):
        """Hash using BLAKE3"""
        if not BLAKE3_AVAILABLE:
            raise ImportError("blake3 module not available. Install Rust and blake3 package, or use SHA-256/SHA-512 instead.")
        
        if isinstance(data, str):
            data = data.encode('utf-8')
        
        hash_obj = blake3.blake3(data)
        return {
            'hash': hash_obj.hexdigest(),
            'algorithm': 'BLAKE3'
        }
    
    @staticmethod
    def verify_hash(data, hash_value, algorithm='sha256'):
        """Verify hash"""
        algorithm_lower = algorithm.lower()
        
        if algorithm_lower in ['sha256', 'sha-256']:
            computed = Hashing.hash_sha256(data)
        elif algorithm_lower in ['sha512', 'sha-512']:
            computed = Hashing.hash_sha512(data)
        elif algorithm_lower == 'blake3':
            computed = Hashing.hash_blake3(data)
        else:
            raise ValueError("Unsupported algorithm")
        
        return computed['hash'].lower() == hash_value.lower()