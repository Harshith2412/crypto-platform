"""
Digital Signature Operations
- RSA-PSS
- ECDSA
- Ed25519
"""

import base64
from cryptography.hazmat.primitives.asymmetric import rsa, ec, ed25519, padding
from cryptography.hazmat.primitives import hashes, serialization


class DigitalSignatures:
    
    @staticmethod
    def generate_rsa_pss_keypair(key_size=4096):
        """Generate RSA key pair for PSS signatures"""
        private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=key_size
        )
        public_key = private_key.public_key()
        
        private_pem = private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        )
        
        public_pem = public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )
        
        return {
            'private_key': private_pem.decode('utf-8'),
            'public_key': public_pem.decode('utf-8'),
            'algorithm': f'RSA-PSS-{key_size}'
        }
    
    @staticmethod
    def sign_rsa_pss(message, private_key_pem):
        """Sign using RSA-PSS"""
        if isinstance(private_key_pem, str):
            private_key_pem = private_key_pem.encode('utf-8')
        if isinstance(message, str):
            message = message.encode('utf-8')
        
        private_key = serialization.load_pem_private_key(private_key_pem, password=None)
        
        signature = private_key.sign(
            message,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )
        
        return base64.b64encode(signature).decode('utf-8')
    
    @staticmethod
    def verify_rsa_pss(message, signature_b64, public_key_pem):
        """Verify RSA-PSS signature"""
        if isinstance(public_key_pem, str):
            public_key_pem = public_key_pem.encode('utf-8')
        if isinstance(message, str):
            message = message.encode('utf-8')
        
        public_key = serialization.load_pem_public_key(public_key_pem)
        signature = base64.b64decode(signature_b64)
        
        try:
            public_key.verify(
                signature,
                message,
                padding.PSS(
                    mgf=padding.MGF1(hashes.SHA256()),
                    salt_length=padding.PSS.MAX_LENGTH
                ),
                hashes.SHA256()
            )
            return True
        except Exception:
            return False
    
    @staticmethod
    def generate_ecdsa_keypair(curve='secp256r1'):
        """Generate ECDSA key pair"""
        curve_map = {
            'secp256r1': ec.SECP256R1(),
            'secp384r1': ec.SECP384R1(),
            'secp521r1': ec.SECP521R1()
        }
        
        private_key = ec.generate_private_key(curve_map.get(curve, ec.SECP256R1()))
        public_key = private_key.public_key()
        
        private_pem = private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        )
        
        public_pem = public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )
        
        return {
            'private_key': private_pem.decode('utf-8'),
            'public_key': public_pem.decode('utf-8'),
            'algorithm': f'ECDSA-{curve}'
        }
    
    @staticmethod
    def sign_ecdsa(message, private_key_pem):
        """Sign using ECDSA"""
        if isinstance(private_key_pem, str):
            private_key_pem = private_key_pem.encode('utf-8')
        if isinstance(message, str):
            message = message.encode('utf-8')
        
        private_key = serialization.load_pem_private_key(private_key_pem, password=None)
        
        signature = private_key.sign(
            message,
            ec.ECDSA(hashes.SHA256())
        )
        
        return base64.b64encode(signature).decode('utf-8')
    
    @staticmethod
    def verify_ecdsa(message, signature_b64, public_key_pem):
        """Verify ECDSA signature"""
        if isinstance(public_key_pem, str):
            public_key_pem = public_key_pem.encode('utf-8')
        if isinstance(message, str):
            message = message.encode('utf-8')
        
        public_key = serialization.load_pem_public_key(public_key_pem)
        signature = base64.b64decode(signature_b64)
        
        try:
            public_key.verify(
                signature,
                message,
                ec.ECDSA(hashes.SHA256())
            )
            return True
        except Exception:
            return False
    
    @staticmethod
    def generate_ed25519_keypair():
        """Generate Ed25519 key pair"""
        private_key = ed25519.Ed25519PrivateKey.generate()
        public_key = private_key.public_key()
        
        private_pem = private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        )
        
        public_pem = public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )
        
        return {
            'private_key': private_pem.decode('utf-8'),
            'public_key': public_pem.decode('utf-8'),
            'algorithm': 'Ed25519'
        }
    
    @staticmethod
    def sign_ed25519(message, private_key_pem):
        """Sign using Ed25519"""
        if isinstance(private_key_pem, str):
            private_key_pem = private_key_pem.encode('utf-8')
        if isinstance(message, str):
            message = message.encode('utf-8')
        
        private_key = serialization.load_pem_private_key(private_key_pem, password=None)
        
        signature = private_key.sign(message)
        
        return base64.b64encode(signature).decode('utf-8')
    
    @staticmethod
    def verify_ed25519(message, signature_b64, public_key_pem):
        """Verify Ed25519 signature"""
        if isinstance(public_key_pem, str):
            public_key_pem = public_key_pem.encode('utf-8')
        if isinstance(message, str):
            message = message.encode('utf-8')
        
        public_key = serialization.load_pem_public_key(public_key_pem)
        signature = base64.b64decode(signature_b64)
        
        try:
            public_key.verify(signature, message)
            return True
        except Exception:
            return False