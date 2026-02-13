# Comprehensive Cryptographic Web Platform

A full-featured web application for cryptographic operations including symmetric/asymmetric encryption, digital signatures, key exchange protocols, hashing, MAC operations, password hashing, and post-quantum cryptography demonstrations.

Built with Python Flask and modern web technologies, secured with TLS/HTTPS encryption.

---

##  Features

### Symmetric Encryption
- **AES-256-GCM**: Advanced Encryption Standard with Galois/Counter Mode
- **ChaCha20-Poly1305**: Modern stream cipher with authenticated encryption

### Asymmetric Encryption
- **RSA-4096**: Industry-standard public-key cryptography
- **ECC**: Elliptic Curve Cryptography (SECP256R1, SECP384R1, SECP521R1)

### Key Exchange Protocols
- **Diffie-Hellman (DH)**: Classic key agreement protocol
- **ECDH**: Elliptic Curve Diffie-Hellman for efficient key exchange

### Cryptographic Hashing
- **SHA-256**: Secure Hash Algorithm (256-bit)
- **SHA-512**: Secure Hash Algorithm (512-bit)

### Digital Signatures
- **RSA-PSS**: RSA with Probabilistic Signature Scheme
- **ECDSA**: Elliptic Curve Digital Signature Algorithm
- **Ed25519**: Edwards-curve signatures (fast and secure)

### Message Authentication Codes (MAC)
- **HMAC-SHA256**: Hash-based Message Authentication Code
- **CMAC**: Cipher-based MAC using AES-256

### Password Hashing
- **bcrypt**: Adaptive hash function with configurable work factor
- **Argon2**: Winner of Password Hashing Competition (memory-hard)
- **PBKDF2**: Password-Based Key Derivation Function 2

### Post-Quantum Cryptography (Simulated)
- **ML-KEM (Kyber)**: Key Encapsulation Mechanism
- **ML-DSA (Dilithium)**: Digital Signature Algorithm
- **Falcon**: Fast Fourier Lattice-based Compact Signatures

> **Note**: PQC implementations are simulated for demonstration. For production, use `liboqs-python`.


## Security Features

### TLS/HTTPS Encryption
- All communications encrypted over HTTPS
- TLS 1.2+ protocol
- Self-signed certificates for development
- Certificates auto-generated on first run

### Secure Cryptographic Implementations
- Industry-standard algorithms
- Authenticated encryption (GCM, Poly1305)
- Secure random number generation
- No hardcoded secrets

### Best Practices
- Passwords hashed with adaptive algorithms
- Salted password hashes
- OAEP padding for RSA
- PSS padding for RSA signatures
- Authenticated encryption modes only

### Security Notes
- **Development Only**: Self-signed certificates
- **Education/Demo**: PQC algorithms are simulated
- **No Persistence**: Data not stored (in-memory only)
- **Private Keys**: Never share or store insecurely


This platform is perfect for:
- Symmetric vs Asymmetric encryption
- Key exchange protocols
- Digital signatures and verification
- Message authentication
- Password security
- Post-quantum cryptography
- TLS/HTTPS communication


## 📈 Future Enhancements

Potential features to add:
- [ ] User authentication
- [ ] Peer-to-peer encrypted messaging
- [ ] File encryption/decryption
- [ ] Real PQC with liboqs-python
- [ ] WebSocket-based real-time key exchange
- [ ] Encrypted file storage
- [ ] Multi-language support
- [ ] Algorithm benchmarking
- [ ] Educational tutorials

## ⚖️ License

This project is for **educational purposes**. Use at your own risk.

**Disclaimer**: This platform is intended for learning and demonstration. Do not use for production security-critical applications without proper security audit and modifications.

## Acknowledgments

- Built with Flask and Python cryptography libraries
- Uses industry-standard algorithms
- Inspired by modern cryptographic standards (NIST, IETF)
- Educational resources from NIST, Cryptography.io, and OpenSSL


**Built by Harshith Madhavaram | Northeastern University | 2025**