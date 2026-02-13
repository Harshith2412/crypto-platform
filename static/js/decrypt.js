// Symmetric Decryption
async function decryptSymmetric() {
    const ciphertext = document.getElementById('sym-dec-ciphertext').value;
    const key = document.getElementById('sym-dec-key').value;
    const nonce = document.getElementById('sym-dec-nonce').value;
    const algorithm = document.getElementById('sym-dec-algorithm').value;
    
    if (!ciphertext || !key || !nonce) {
        showError('Please enter ciphertext, key, and nonce');
        return;
    }
    
    try {
        const result = await apiRequest('/api/decrypt/symmetric', 'POST', { ciphertext, key, nonce, algorithm });
        
        document.getElementById('sym-dec-plaintext').value = result.plaintext;
        document.getElementById('sym-dec-result').style.display = 'block';
    } catch (error) {
        console.error('Decryption failed:', error);
    }
}

// Asymmetric Decryption
async function decryptAsymmetric() {
    const ciphertext = document.getElementById('asym-dec-ciphertext').value;
    const private_key = document.getElementById('asym-dec-private-key').value;
    
    if (!ciphertext || !private_key) {
        showError('Please enter ciphertext and private key');
        return;
    }
    
    try {
        const result = await apiRequest('/api/decrypt/asymmetric', 'POST', { ciphertext, private_key });
        
        document.getElementById('asym-dec-plaintext').value = result.plaintext;
        document.getElementById('asym-dec-result').style.display = 'block';
    } catch (error) {
        console.error('Decryption failed:', error);
    }
}

// PQC Decapsulation
async function decapsulatePQC() {
    const ciphertext = document.getElementById('pqc-dec-ciphertext').value;
    const private_key = document.getElementById('pqc-dec-private-key').value;
    
    if (!ciphertext || !private_key) {
        showError('Please enter ciphertext and private key');
        return;
    }
    
    try {
        const result = await apiRequest('/api/pqc/decapsulate', 'POST', { ciphertext, private_key });
        
        document.getElementById('pqc-dec-shared-secret').value = result.shared_secret;
        document.getElementById('pqc-dec-result').style.display = 'block';
    } catch (error) {
        console.error('Decapsulation failed:', error);
    }
}
EOF
cat > /home/claude/crypto-platform/static/js/hash.js << 'EOF'
async function computeHash() {
    const message = document.getElementById('hash-message').value;
    const algorithm = document.getElementById('hash-algorithm').value;
    
    if (!message) {
        showError('Please enter a message');
        return;
    }
    
    try {
        const result = await apiRequest('/api/hash', 'POST', { message, algorithm });
        
        const resultDiv = document.getElementById('hash-result');
        resultDiv.innerHTML = `
            <div class="result-section">
                <h4>Hash Result:</h4>
                <div class="result-item">
                    <label>Algorithm: ${result.algorithm}</label>
                    <input type="text" class="form-control" value="${result.hash}" readonly>
                    <button onclick="copyToClipboard('hash-output')" class="btn btn-sm">Copy</button>
                </div>
            </div>
        `;
        resultDiv.style.display = 'block';
    } catch (error) {
        console.error('Hashing failed:', error);
    }
}
EOF
cat > /home/claude/crypto-platform/static/js/keyexchange.js << 'EOF'
async function generateKexKeypair() {
    const algorithm = document.getElementById('kex-algorithm').value;
    
    try {
        const result = await apiRequest('/api/keypair/keyexchange', 'POST', { algorithm });
        
        const resultDiv = document.getElementById('kex-result');
        resultDiv.innerHTML = `
            <div class="result-section">
                <h4>Key Exchange Keypair:</h4>
                <div class="result-item">
                    <label>Public Key:</label>
                    <textarea class="form-control" rows="5" readonly>${result.public_key}</textarea>
                </div>
                <div class="result-item">
                    <label>Private Key:</label>
                    <textarea class="form-control" rows="8" readonly>${result.private_key}</textarea>
                </div>
                <p style="margin-top:1rem;">Share your public key with your peer and use their public key with your private key to compute the shared secret.</p>
            </div>
        `;
        resultDiv.style.display = 'block';
    } catch (error) {
        console.error('Key generation failed:', error);
    }
}
EOF
cat > /home/claude/crypto-platform/static/js/sign.js << 'EOF'
async function generateSigKeypair() {
    const algorithm = document.getElementById('sig-algorithm').value;
    
    try {
        let result;
        if (algorithm === 'mldsa' || algorithm === 'falcon') {
            result = await apiRequest('/api/keypair/pqc', 'POST', { algorithm });
        } else {
            result = await apiRequest('/api/keypair/signature', 'POST', { algorithm });
        }
        
        const resultDiv = document.getElementById('sig-result');
        resultDiv.innerHTML = `
            <div class="result-section">
                <h4>Signature Keypair:</h4>
                <div class="result-item">
                    <label>Public Key:</label>
                    <textarea class="form-control" rows="5" readonly>${result.public_key}</textarea>
                </div>
                <div class="result-item">
                    <label>Private Key:</label>
                    <textarea class="form-control" rows="8" readonly>${result.private_key}</textarea>
                </div>
            </div>
        `;
        resultDiv.style.display = 'block';
    } catch (error) {
        console.error('Keypair generation failed:', error);
    }
}
EOF
cat > /home/claude/crypto-platform/static/js/mac.js << 'EOF'
async function generateMAC() {
    const message = document.getElementById('mac-message').value;
    const algorithm = document.getElementById('mac-algorithm').value;
    
    if (!message) {
        showError('Please enter a message');
        return;
    }
    
    try {
        const result = await apiRequest('/api/mac/generate', 'POST', { message, algorithm });
        
        const resultDiv = document.getElementById('mac-result');
        resultDiv.innerHTML = `
            <div class="result-section">
                <h4>MAC Result:</h4>
                <div class="result-item">
                    <label>MAC:</label>
                    <input type="text" class="form-control" value="${result.mac}" readonly>
                </div>
                <div class="result-item">
                    <label>Key:</label>
                    <input type="text" class="form-control" value="${result.key}" readonly>
                </div>
            </div>
        `;
        resultDiv.style.display = 'block';
    } catch (error) {
        console.error('MAC generation failed:', error);
    }
}
EOF
cat > /home/claude/crypto-platform/static/js/password.js << 'EOF'
async function hashPassword() {
    const password = document.getElementById('pwd-input').value;
    const algorithm = document.getElementById('pwd-algorithm').value;
    
    if (!password) {
        showError('Please enter a password');
        return;
    }
    
    try {
        const result = await apiRequest('/api/password/hash', 'POST', { password, algorithm });
        
        const resultDiv = document.getElementById('pwd-result');
        resultDiv.innerHTML = `
            <div class="result-section">
                <h4>Password Hash:</h4>
                <div class="result-item">
                    <label>Hash:</label>
                    <input type="text" class="form-control" value="${result.hash}" readonly>
                </div>
                <p style="margin-top:1rem;">Store this hash securely. Never store plain passwords!</p>
            </div>
        `;
        resultDiv.style.display = 'block';
    } catch (error) {
        console.error('Password hashing failed:', error);
    }
}