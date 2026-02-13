// Digital Signatures JavaScript - RSA-PSS, ECDSA, Ed25519, PQC

async function generateSigKeypair() {
    const algorithm = document.getElementById('sig-algorithm').value;
    const curve = document.getElementById('sig-curve') ? document.getElementById('sig-curve').value : 'secp256r1';
    
    try {
        let result;
        
        if (algorithm === 'mldsa' || algorithm === 'falcon') {
            // Post-quantum signatures
            const variant = algorithm === 'mldsa' ? 'mldsa65' : 'falcon512';
            result = await apiRequest('/api/keypair/pqc', 'POST', { algorithm, variant });
        } else {
            // Classical signatures
            const data = { algorithm };
            if (algorithm === 'ecdsa') {
                data.curve = curve;
            }
            result = await apiRequest('/api/keypair/signature', 'POST', data);
        }
        
        const resultDiv = document.getElementById('sig-result');
        resultDiv.innerHTML = `
            <div class="result-section">
                <h4>Signature Keypair Generated:</h4>
                <div class="result-item">
                    <label>Algorithm: ${result.algorithm}</label>
                </div>
                <div class="result-item">
                    <label>Public Key (For verification):</label>
                    <textarea class="form-control" id="sig-public" rows="5" readonly>${result.public_key}</textarea>
                    <button onclick="copyToClipboard('sig-public')" class="btn btn-sm">Copy</button>
                </div>
                <div class="result-item">
                    <label>Private Key (For signing - Keep secure!):</label>
                    <textarea class="form-control" id="sig-private" rows="8" readonly>${result.private_key}</textarea>
                    <button onclick="copyToClipboard('sig-private')" class="btn btn-sm">Copy</button>
                </div>
                <div style="margin-top: 2rem;">
                    <h4>Sign a Message:</h4>
                    <div class="form-group">
                        <label>Message:</label>
                        <textarea id="sig-message" class="form-control" rows="4" placeholder="Enter message to sign..."></textarea>
                    </div>
                    <button onclick="signMessage('${algorithm}', '${result.private_key}')" class="btn btn-primary">Sign Message</button>
                    <div id="sig-sign-result" style="display:none; margin-top:1rem;">
                        <div class="result-item">
                            <label>Signature:</label>
                            <textarea class="form-control" id="sig-signature" rows="4" readonly></textarea>
                            <button onclick="copyToClipboard('sig-signature')" class="btn btn-sm">Copy</button>
                        </div>
                    </div>
                </div>
                <div style="margin-top: 2rem;">
                    <h4>Verify a Signature:</h4>
                    <div class="form-group">
                        <label>Message:</label>
                        <textarea id="verify-message" class="form-control" rows="4" placeholder="Enter original message..."></textarea>
                    </div>
                    <div class="form-group">
                        <label>Signature:</label>
                        <textarea id="verify-signature" class="form-control" rows="4" placeholder="Paste signature here..."></textarea>
                    </div>
                    <div class="form-group">
                        <label>Public Key:</label>
                        <textarea id="verify-public" class="form-control" rows="5" placeholder="Paste public key here...">${result.public_key}</textarea>
                    </div>
                    <button onclick="verifySignature('${algorithm}')" class="btn btn-secondary">Verify Signature</button>
                    <div id="sig-verify-result" style="display:none; margin-top:1rem;">
                        <div class="alert" id="verify-alert"></div>
                    </div>
                </div>
            </div>
        `;
        resultDiv.style.display = 'block';
        showSuccess('Keypair generated successfully!');
    } catch (error) {
        console.error('Keypair generation failed:', error);
    }
}

async function signMessage(algorithm, privateKey) {
    const message = document.getElementById('sig-message').value;
    
    if (!message) {
        showError('Please enter a message to sign');
        return;
    }
    
    try {
        let result;
        
        if (algorithm === 'mldsa' || algorithm === 'falcon') {
            result = await apiRequest('/api/pqc/sign', 'POST', {
                algorithm,
                message,
                private_key: privateKey
            });
        } else {
            result = await apiRequest('/api/sign', 'POST', {
                algorithm,
                message,
                private_key: privateKey
            });
        }
        
        document.getElementById('sig-signature').value = result.signature;
        document.getElementById('sig-sign-result').style.display = 'block';
        
        // Auto-fill verify fields
        document.getElementById('verify-message').value = message;
        document.getElementById('verify-signature').value = result.signature;
        
        showSuccess('Message signed successfully!');
    } catch (error) {
        console.error('Signing failed:', error);
    }
}

async function verifySignature(algorithm) {
    const message = document.getElementById('verify-message').value;
    const signature = document.getElementById('verify-signature').value;
    const publicKey = document.getElementById('verify-public').value;
    
    if (!message || !signature || !publicKey) {
        showError('Please enter message, signature, and public key');
        return;
    }
    
    try {
        let result;
        
        if (algorithm === 'mldsa' || algorithm === 'falcon') {
            result = await apiRequest('/api/pqc/verify', 'POST', {
                algorithm,
                message,
                signature,
                public_key: publicKey
            });
        } else {
            result = await apiRequest('/api/verify', 'POST', {
                algorithm,
                message,
                signature,
                public_key: publicKey
            });
        }
        
        const alertDiv = document.getElementById('verify-alert');
        if (result.valid) {
            alertDiv.className = 'alert alert-success';
            alertDiv.innerHTML = '✓ Signature is VALID! The message is authentic.';
        } else {
            alertDiv.className = 'alert alert-danger';
            alertDiv.innerHTML = '✗ Signature is INVALID! The message may have been tampered with.';
        }
        
        document.getElementById('sig-verify-result').style.display = 'block';
    } catch (error) {
        console.error('Verification failed:', error);
    }
}