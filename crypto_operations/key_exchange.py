"""
Key Exchange Operations
- Diffie-Hellman (DH)
- Elliptic Curve Diffie-Hellman (ECDH)
"""

import base64
from cryptography.hazmat.primitives.asymmetric import dh, ec
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives import hashes


class KeyExchange:
    
    @staticmethod
    def generate_dh_parameters(key_size=2048):
        """Generate DH parameters"""
        parameters = dh.generate_parameters(generator=2, key_size=key_size)
        
        parameters_pem = parameters.parameter_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.ParameterFormat.PKCS3
        )
        
        return parameters_pem.decode('utf-8')
    
    @staticmethod
    def generate_dh_keypair(parameters_pem=None, key_size=2048):
        """Generate DH key pair"""
        if parameters_pem:
            if isinstance(parameters_pem, str):
                parameters_pem = parameters_pem.encode('utf-8')
            parameters = serialization.load_pem_parameters(parameters_pem)
        else:
            parameters = dh.generate_parameters(generator=2, key_size=key_size)
        
        private_key = parameters.generate_private_key()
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
        
        parameters_pem = parameters.parameter_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.ParameterFormat.PKCS3
        )
        
        return {
            'private_key': private_pem.decode('utf-8'),
            'public_key': public_pem.decode('utf-8'),
            'parameters': parameters_pem.decode('utf-8'),
            'algorithm': f'DH-{key_size}'
        }
    
    @staticmethod
    def compute_dh_shared_secret(private_key_pem, peer_public_key_pem):
        """Compute DH shared secret"""
        if isinstance(private_key_pem, str):
            private_key_pem = private_key_pem.encode('utf-8')
        if isinstance(peer_public_key_pem, str):
            peer_public_key_pem = peer_public_key_pem.encode('utf-8')
        
        private_key = serialization.load_pem_private_key(private_key_pem, password=None)
        peer_public_key = serialization.load_pem_public_key(peer_public_key_pem)
        
        shared_key = private_key.exchange(peer_public_key)
        
        # Derive a key using HKDF
        derived_key = HKDF(
            algorithm=hashes.SHA256(),
            length=32,
            salt=None,
            info=b'handshake data'
        ).derive(shared_key)
        
        return base64.b64encode(derived_key).decode('utf-8')
    
    @staticmethod
    def generate_ecdh_keypair(curve='secp256r1'):
        """Generate ECDH key pair"""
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
            'algorithm': f'ECDH-{curve}'
        }
    
    @staticmethod
    def compute_ecdh_shared_secret(private_key_pem, peer_public_key_pem):
        """Compute ECDH shared secret"""
        if isinstance(private_key_pem, str):
            private_key_pem = private_key_pem.encode('utf-8')
        if isinstance(peer_public_key_pem, str):
            peer_public_key_pem = peer_public_key_pem.encode('utf-8')
        
        private_key = serialization.load_pem_private_key(private_key_pem, password=None)
        peer_public_key = serialization.load_pem_public_key(peer_public_key_pem)
        
        shared_key = private_key.exchange(ec.ECDH(), peer_public_key)
        
        # Derive a key using HKDF
        derived_key = HKDF(
            algorithm=hashes.SHA256(),
            length=32,
            salt=None,
            info=b'handshake data'
        ).derive(shared_key)
        
        return base64.b64encode(derived_key).decode('utf-8')