"""
Asymmetric Encryption Operations
- RSA-4096
- ECC (Elliptic Curve Cryptography)
"""

import base64
from cryptography.hazmat.primitives.asymmetric import rsa, ec, padding
from cryptography.hazmat.primitives import hashes, serialization


class AsymmetricCrypto:
    
    @staticmethod
    def generate_rsa_keypair(key_size=4096):
        """Generate RSA-4096 key pair"""
        private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=key_size
        )
        public_key = private_key.public_key()
        
        # Serialize keys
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
            'algorithm': f'RSA-{key_size}'
        }
    
    @staticmethod
    def encrypt_rsa(plaintext, public_key_pem):
        """Encrypt using RSA-OAEP"""
        if isinstance(public_key_pem, str):
            public_key_pem = public_key_pem.encode('utf-8')
        
        public_key = serialization.load_pem_public_key(public_key_pem)
        
        if isinstance(plaintext, str):
            plaintext = plaintext.encode('utf-8')
        
        ciphertext = public_key.encrypt(
            plaintext,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
        )
        
        return base64.b64encode(ciphertext).decode('utf-8')
    
    @staticmethod
    def decrypt_rsa(ciphertext_b64, private_key_pem):
        """Decrypt using RSA-OAEP"""
        if isinstance(private_key_pem, str):
            private_key_pem = private_key_pem.encode('utf-8')
        
        private_key = serialization.load_pem_private_key(private_key_pem, password=None)
        ciphertext = base64.b64decode(ciphertext_b64)
        
        plaintext = private_key.decrypt(
            ciphertext,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
        )
        
        return plaintext.decode('utf-8')
    
    @staticmethod
    def generate_ecc_keypair(curve='secp256r1'):
        """Generate ECC key pair"""
        curve_map = {
            'secp256r1': ec.SECP256R1(),
            'secp384r1': ec.SECP384R1(),
            'secp521r1': ec.SECP521R1()
        }
        
        private_key = ec.generate_private_key(curve_map.get(curve, ec.SECP256R1()))
        public_key = private_key.public_key()
        
        # Serialize keys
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
            'algorithm': f'ECC-{curve}'
        }