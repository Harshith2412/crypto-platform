"""
Comprehensive Cryptographic Web Platform
Main Flask Application
"""

from flask import Flask, render_template, request, jsonify
from config import Config
import os
import ssl

# Import crypto operations
from crypto_operations.symmetric import SymmetricCrypto
from crypto_operations.asymmetric import AsymmetricCrypto
from crypto_operations.key_exchange import KeyExchange
from crypto_operations.hashing import Hashing
from crypto_operations.signatures import DigitalSignatures
from crypto_operations.mac import MACOperations
from crypto_operations.password_hashing import PasswordHashing
from crypto_operations.post_quantum import PostQuantumCrypto

app = Flask(__name__)
app.config.from_object(Config)

# Check for optional dependencies (BLAKE3)
try:
    if not Hashing.BLAKE3_AVAILABLE:
        print("\n" + "="*60)
        print("⚠️  BLAKE3 Not Available")
        print("="*60)
        print("BLAKE3 hashing is disabled (requires Rust compiler)")
        print("Available algorithms: SHA-256, SHA-512")
        print("\nTo enable BLAKE3:")
        print("  1. Install Rust: https://rustup.rs/")
        print("  2. Run: pip install blake3")
        print("="*60 + "\n")
except Exception as e:
    print(f"Warning: Could not check BLAKE3 availability: {e}")


# ==================== ROUTES ====================

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')


@app.route('/encrypt')
def encrypt_page():
    """Encryption page"""
    return render_template('encrypt.html')


@app.route('/decrypt')
def decrypt_page():
    """Decryption page"""
    return render_template('decrypt.html')


@app.route('/key-exchange')
def key_exchange_page():
    """Key exchange page"""
    return render_template('key_exchange.html')


@app.route('/hash')
def hash_page():
    """Hashing page"""
    return render_template('hash.html')


@app.route('/sign')
def sign_page():
    """Digital signatures page"""
    return render_template('sign.html')


@app.route('/mac')
def mac_page():
    """MAC operations page"""
    return render_template('mac.html')


@app.route('/password')
def password_page():
    """Password hashing page"""
    return render_template('password.html')


# ==================== API ENDPOINTS ====================

# Symmetric Encryption APIs
@app.route('/api/encrypt/symmetric', methods=['POST'])
def api_encrypt_symmetric():
    """Symmetric encryption endpoint"""
    try:
        data = request.get_json()
        plaintext = data.get('plaintext')
        algorithm = data.get('algorithm', 'aes256')
        key = data.get('key')
        
        if key:
            import base64
            key = base64.b64decode(key)
        
        if algorithm == 'aes256':
            result = SymmetricCrypto.encrypt_aes_gcm(plaintext, key)
        elif algorithm == 'chacha20':
            result = SymmetricCrypto.encrypt_chacha20_poly1305(plaintext, key)
        else:
            return jsonify({'error': 'Unsupported algorithm'}), 400
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/decrypt/symmetric', methods=['POST'])
def api_decrypt_symmetric():
    """Symmetric decryption endpoint"""
    try:
        data = request.get_json()
        ciphertext = data.get('ciphertext')
        key = data.get('key')
        nonce = data.get('nonce')
        algorithm = data.get('algorithm', 'aes256')
        
        if algorithm == 'aes256':
            plaintext = SymmetricCrypto.decrypt_aes_gcm(ciphertext, key, nonce)
        elif algorithm == 'chacha20':
            plaintext = SymmetricCrypto.decrypt_chacha20_poly1305(ciphertext, key, nonce)
        else:
            return jsonify({'error': 'Unsupported algorithm'}), 400
        
        return jsonify({'plaintext': plaintext, 'algorithm': algorithm})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# Asymmetric Encryption APIs
@app.route('/api/keypair/asymmetric', methods=['POST'])
def api_generate_asymmetric_keypair():
    """Generate asymmetric keypair"""
    try:
        data = request.get_json()
        algorithm = data.get('algorithm', 'rsa4096')
        
        if algorithm == 'rsa4096':
            result = AsymmetricCrypto.generate_rsa_keypair(4096)
        elif algorithm.startswith('ecc'):
            curve = data.get('curve', 'secp256r1')
            result = AsymmetricCrypto.generate_ecc_keypair(curve)
        else:
            return jsonify({'error': 'Unsupported algorithm'}), 400
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/encrypt/asymmetric', methods=['POST'])
def api_encrypt_asymmetric():
    """Asymmetric encryption endpoint"""
    try:
        data = request.get_json()
        plaintext = data.get('plaintext')
        public_key = data.get('public_key')
        
        ciphertext = AsymmetricCrypto.encrypt_rsa(plaintext, public_key)
        
        return jsonify({'ciphertext': ciphertext, 'algorithm': 'RSA-4096-OAEP'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/decrypt/asymmetric', methods=['POST'])
def api_decrypt_asymmetric():
    """Asymmetric decryption endpoint"""
    try:
        data = request.get_json()
        ciphertext = data.get('ciphertext')
        private_key = data.get('private_key')
        
        plaintext = AsymmetricCrypto.decrypt_rsa(ciphertext, private_key)
        
        return jsonify({'plaintext': plaintext, 'algorithm': 'RSA-4096-OAEP'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# Key Exchange APIs
@app.route('/api/keypair/keyexchange', methods=['POST'])
def api_generate_keyexchange_keypair():
    """Generate key exchange keypair"""
    try:
        data = request.get_json()
        algorithm = data.get('algorithm', 'ecdh')
        
        if algorithm == 'dh':
            result = KeyExchange.generate_dh_keypair()
        elif algorithm == 'ecdh':
            curve = data.get('curve', 'secp256r1')
            result = KeyExchange.generate_ecdh_keypair(curve)
        else:
            return jsonify({'error': 'Unsupported algorithm'}), 400
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/keyexchange/shared-secret', methods=['POST'])
def api_compute_shared_secret():
    """Compute shared secret"""
    try:
        data = request.get_json()
        algorithm = data.get('algorithm', 'ecdh')
        private_key = data.get('private_key')
        peer_public_key = data.get('peer_public_key')
        
        if algorithm == 'dh':
            shared_secret = KeyExchange.compute_dh_shared_secret(private_key, peer_public_key)
        elif algorithm == 'ecdh':
            shared_secret = KeyExchange.compute_ecdh_shared_secret(private_key, peer_public_key)
        else:
            return jsonify({'error': 'Unsupported algorithm'}), 400
        
        return jsonify({'shared_secret': shared_secret, 'algorithm': algorithm})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# Hashing APIs
@app.route('/api/hash', methods=['POST'])
def api_hash():
    """Hashing endpoint with BLAKE3 error handling"""
    try:
        data = request.get_json()
        message = data.get('message')
        algorithm = data.get('algorithm', 'sha256')
        
        if algorithm == 'sha256':
            result = Hashing.hash_sha256(message)
        elif algorithm == 'sha512':
            result = Hashing.hash_sha512(message)
        elif algorithm == 'blake3':
            try:
                result = Hashing.hash_blake3(message)
            except ImportError:
                return jsonify({
                    'error': 'BLAKE3 not available. Please use SHA-256 or SHA-512, or install Rust and blake3 package.',
                    'available_algorithms': ['sha256', 'sha512']
                }), 400
        else:
            return jsonify({'error': 'Unsupported algorithm'}), 400
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# Digital Signature APIs
@app.route('/api/keypair/signature', methods=['POST'])
def api_generate_signature_keypair():
    """Generate signature keypair"""
    try:
        data = request.get_json()
        algorithm = data.get('algorithm', 'rsa-pss')
        
        if algorithm == 'rsa-pss':
            result = DigitalSignatures.generate_rsa_pss_keypair()
        elif algorithm == 'ecdsa':
            curve = data.get('curve', 'secp256r1')
            result = DigitalSignatures.generate_ecdsa_keypair(curve)
        elif algorithm == 'ed25519':
            result = DigitalSignatures.generate_ed25519_keypair()
        else:
            return jsonify({'error': 'Unsupported algorithm'}), 400
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/sign', methods=['POST'])
def api_sign():
    """Sign message endpoint"""
    try:
        data = request.get_json()
        message = data.get('message')
        private_key = data.get('private_key')
        algorithm = data.get('algorithm', 'rsa-pss')
        
        if algorithm == 'rsa-pss':
            signature = DigitalSignatures.sign_rsa_pss(message, private_key)
        elif algorithm == 'ecdsa':
            signature = DigitalSignatures.sign_ecdsa(message, private_key)
        elif algorithm == 'ed25519':
            signature = DigitalSignatures.sign_ed25519(message, private_key)
        else:
            return jsonify({'error': 'Unsupported algorithm'}), 400
        
        return jsonify({'signature': signature, 'algorithm': algorithm})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/verify', methods=['POST'])
def api_verify():
    """Verify signature endpoint"""
    try:
        data = request.get_json()
        message = data.get('message')
        signature = data.get('signature')
        public_key = data.get('public_key')
        algorithm = data.get('algorithm', 'rsa-pss')
        
        if algorithm == 'rsa-pss':
            valid = DigitalSignatures.verify_rsa_pss(message, signature, public_key)
        elif algorithm == 'ecdsa':
            valid = DigitalSignatures.verify_ecdsa(message, signature, public_key)
        elif algorithm == 'ed25519':
            valid = DigitalSignatures.verify_ed25519(message, signature, public_key)
        else:
            return jsonify({'error': 'Unsupported algorithm'}), 400
        
        return jsonify({'valid': valid, 'algorithm': algorithm})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# MAC APIs
@app.route('/api/mac/generate', methods=['POST'])
def api_generate_mac():
    """Generate MAC endpoint"""
    try:
        data = request.get_json()
        message = data.get('message')
        algorithm = data.get('algorithm', 'hmac-sha256')
        key = data.get('key')
        
        if key:
            import base64
            key = base64.b64decode(key)
        
        if algorithm == 'hmac-sha256':
            result = MACOperations.generate_hmac_sha256(message, key)
        elif algorithm == 'cmac':
            result = MACOperations.generate_cmac(message, key)
        else:
            return jsonify({'error': 'Unsupported algorithm'}), 400
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/mac/verify', methods=['POST'])
def api_verify_mac():
    """Verify MAC endpoint"""
    try:
        data = request.get_json()
        message = data.get('message')
        mac = data.get('mac')
        key = data.get('key')
        algorithm = data.get('algorithm', 'hmac-sha256')
        
        if algorithm == 'hmac-sha256':
            valid = MACOperations.verify_hmac_sha256(message, mac, key)
        elif algorithm == 'cmac':
            valid = MACOperations.verify_cmac(message, mac, key)
        else:
            return jsonify({'error': 'Unsupported algorithm'}), 400
        
        return jsonify({'valid': valid, 'algorithm': algorithm})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# Password Hashing APIs
@app.route('/api/password/hash', methods=['POST'])
def api_hash_password():
    """Hash password endpoint"""
    try:
        data = request.get_json()
        password = data.get('password')
        algorithm = data.get('algorithm', 'bcrypt')
        
        if algorithm == 'bcrypt':
            rounds = data.get('rounds', 12)
            result = PasswordHashing.hash_bcrypt(password, rounds)
        elif algorithm == 'argon2':
            result = PasswordHashing.hash_argon2(password)
        elif algorithm == 'pbkdf2':
            iterations = data.get('iterations', 100000)
            result = PasswordHashing.hash_pbkdf2(password, iterations)
        else:
            return jsonify({'error': 'Unsupported algorithm'}), 400
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/password/verify', methods=['POST'])
def api_verify_password():
    """Verify password endpoint"""
    try:
        data = request.get_json()
        password = data.get('password')
        hash_value = data.get('hash')
        algorithm = data.get('algorithm', 'bcrypt')
        
        if algorithm == 'bcrypt':
            valid = PasswordHashing.verify_bcrypt(password, hash_value)
        elif algorithm == 'argon2':
            valid = PasswordHashing.verify_argon2(password, hash_value)
        elif algorithm == 'pbkdf2':
            salt = data.get('salt')
            iterations = data.get('iterations', 100000)
            valid = PasswordHashing.verify_pbkdf2(password, hash_value, salt, iterations)
        else:
            return jsonify({'error': 'Unsupported algorithm'}), 400
        
        return jsonify({'valid': valid, 'algorithm': algorithm})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# Post-Quantum Cryptography APIs
@app.route('/api/keypair/pqc', methods=['POST'])
def api_generate_pqc_keypair():
    """Generate post-quantum keypair"""
    try:
        data = request.get_json()
        algorithm = data.get('algorithm', 'mlkem')
        
        if algorithm == 'mlkem':
            variant = data.get('variant', 'mlkem768')
            result = PostQuantumCrypto.generate_mlkem_keypair(variant)
        elif algorithm == 'mldsa':
            variant = data.get('variant', 'mldsa65')
            result = PostQuantumCrypto.generate_mldsa_keypair(variant)
        elif algorithm == 'falcon':
            variant = data.get('variant', 'falcon512')
            result = PostQuantumCrypto.generate_falcon_keypair(variant)
        else:
            return jsonify({'error': 'Unsupported algorithm'}), 400
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/pqc/encapsulate', methods=['POST'])
def api_pqc_encapsulate():
    """PQC key encapsulation"""
    try:
        data = request.get_json()
        public_key = data.get('public_key')
        
        result = PostQuantumCrypto.encapsulate_mlkem(public_key)
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/pqc/decapsulate', methods=['POST'])
def api_pqc_decapsulate():
    """PQC key decapsulation"""
    try:
        data = request.get_json()
        ciphertext = data.get('ciphertext')
        private_key = data.get('private_key')
        
        result = PostQuantumCrypto.decapsulate_mlkem(ciphertext, private_key)
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/pqc/sign', methods=['POST'])
def api_pqc_sign():
    """PQC signature"""
    try:
        data = request.get_json()
        message = data.get('message')
        private_key = data.get('private_key')
        algorithm = data.get('algorithm', 'mldsa')
        
        if algorithm == 'mldsa':
            signature = PostQuantumCrypto.sign_mldsa(message, private_key)
        elif algorithm == 'falcon':
            signature = PostQuantumCrypto.sign_falcon(message, private_key)
        else:
            return jsonify({'error': 'Unsupported algorithm'}), 400
        
        return jsonify({'signature': signature, 'algorithm': algorithm})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/pqc/verify', methods=['POST'])
def api_pqc_verify():
    """PQC signature verification"""
    try:
        data = request.get_json()
        message = data.get('message')
        signature = data.get('signature')
        public_key = data.get('public_key')
        algorithm = data.get('algorithm', 'mldsa')
        
        if algorithm == 'mldsa':
            valid = PostQuantumCrypto.verify_mldsa(message, signature, public_key)
        elif algorithm == 'falcon':
            valid = PostQuantumCrypto.verify_falcon(message, signature, public_key)
        else:
            return jsonify({'error': 'Unsupported algorithm'}), 400
        
        return jsonify({'valid': valid, 'algorithm': algorithm})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ==================== MAIN ====================

def generate_self_signed_cert():
    """Generate self-signed certificate for TLS"""
    cert_file = app.config['CERT_FILE']
    key_file = app.config['KEY_FILE']
    
    # Check if certificates already exist
    if os.path.exists(cert_file) and os.path.exists(key_file):
        return
    
    # Generate self-signed certificate
    from cryptography import x509
    from cryptography.x509.oid import NameOID
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import rsa
    import datetime
    
    # Generate private key
    key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048,
    )
    
    # Generate certificate
    subject = issuer = x509.Name([
        x509.NameAttribute(NameOID.COUNTRY_NAME, u"US"),
        x509.NameAttribute(NameOID.STATE_OR_PROVINCE_NAME, u"Massachusetts"),
        x509.NameAttribute(NameOID.LOCALITY_NAME, u"Boston"),
        x509.NameAttribute(NameOID.ORGANIZATION_NAME, u"Crypto Platform"),
        x509.NameAttribute(NameOID.COMMON_NAME, u"localhost"),
    ])
    
    cert = x509.CertificateBuilder().subject_name(
        subject
    ).issuer_name(
        issuer
    ).public_key(
        key.public_key()
    ).serial_number(
        x509.random_serial_number()
    ).not_valid_before(
        datetime.datetime.utcnow()
    ).not_valid_after(
        datetime.datetime.utcnow() + datetime.timedelta(days=365)
    ).add_extension(
        x509.SubjectAlternativeName([
            x509.DNSName(u"localhost"),
            x509.DNSName(u"127.0.0.1"),
        ]),
        critical=False,
    ).sign(key, hashes.SHA256())
    
    # Write certificate and key to files
    os.makedirs('certs', exist_ok=True)
    
    with open(cert_file, "wb") as f:
        f.write(cert.public_bytes(serialization.Encoding.PEM))
    
    with open(key_file, "wb") as f:
        f.write(key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.TraditionalOpenSSL,
            encryption_algorithm=serialization.NoEncryption()
        ))
    
    print(f"✓ Generated self-signed certificate: {cert_file}")


if __name__ == '__main__':
    # Generate self-signed certificate for TLS
    if app.config['TLS_ENABLED']:
        generate_self_signed_cert()
        
        # Create SSL context
        context = ssl.SSLContext(ssl.PROTOCOL_TLSv1_2)
        context.load_cert_chain(app.config['CERT_FILE'], app.config['KEY_FILE'])
        
        print("\n" + "="*60)
        print("🔐 Cryptographic Web Platform")
        print("="*60)
        print("✓ TLS Enabled")
        print(f"✓ Server running on: https://localhost:8000")
        print("="*60 + "\n")
        
        app.run(host='0.0.0.0', port=8000, debug=True, ssl_context=context)
    else:
        print("\n" + "="*60)
        print("🔐 Cryptographic Web Platform")
        print("="*60)
        print("⚠ TLS Disabled (not recommended for production)")
        print(f"✓ Server running on: http://localhost:8000")
        print("="*60 + "\n")
        
        app.run(host='0.0.0.0', port=8000, debug=True)