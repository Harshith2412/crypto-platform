// Key Exchange JavaScript - DH and ECDH

async function generateKexKeypair() {
    const algorithm = document.getElementById('kex-algorithm').value;
    const curve = document.getElementById('kex-curve') ? document.getElementById('kex-curve').value : 'secp256r1';
    
    try {
        const data = { algorithm };
        if (algorithm === 'ecdh') {
            data.curve = curve;
        }
        
        const result = await apiRequest('/api/keypair/keyexchange', 'POST', data);
        
        const resultDiv = document.getElementById('kex-result');
        resultDiv.innerHTML = `
            <div class="result-section">
                <h4>Key Exchange Keypair Generated:</h4>
                <div class="result-item">
                    <label>Algorithm: ${result.algorithm}</label>
                </div>
                <div class="result-item">
                    <label>Public Key (Share this with your peer):</label>
                    <textarea class="form-control" id="kex-public" rows="5" readonly>${result.public_key}</textarea>
                    <button onclick="copyToClipboard('kex-public')" class="btn btn-sm">Copy</button>
                </div>
                <div class="result-item">
                    <label>Private Key (Keep this secure!):</label>
                    <textarea class="form-control" id="kex-private" rows="8" readonly>${result.private_key}</textarea>
                    <button onclick="copyToClipboard('kex-private')" class="btn btn-sm">Copy</button>
                </div>
                <div style="margin-top: 2rem;">
                    <h4>Compute Shared Secret:</h4>
                    <div class="form-group">
                        <label>Peer's Public Key:</label>
                        <textarea id="kex-peer-public" class="form-control" rows="5" placeholder="Paste peer's public key here..."></textarea>
                    </div>
                    <button onclick="computeSharedSecret('${result.algorithm}', '${result.private_key}')" class="btn btn-primary">Compute Shared Secret</button>
                    <div id="kex-shared-result" style="display:none; margin-top:1rem;">
                        <div class="result-item">
                            <label>Shared Secret:</label>
                            <input type="text" class="form-control" id="kex-shared-secret" readonly>
                            <button onclick="copyToClipboard('kex-shared-secret')" class="btn btn-sm">Copy</button>
                        </div>
                    </div>
                </div>
            </div>
        `;
        resultDiv.style.display = 'block';
        showSuccess('Keypair generated successfully!');
    } catch (error) {
        console.error('Key generation failed:', error);
    }
}

async function computeSharedSecret(algorithm, privateKey) {
    const peerPublicKey = document.getElementById('kex-peer-public').value;
    
    if (!peerPublicKey) {
        showError('Please enter peer\'s public key');
        return;
    }
    
    try {
        const algoType = algorithm.toLowerCase().includes('ecdh') ? 'ecdh' : 'dh';
        const result = await apiRequest('/api/keyexchange/shared-secret', 'POST', {
            algorithm: algoType,
            private_key: privateKey,
            peer_public_key: peerPublicKey
        });
        
        document.getElementById('kex-shared-secret').value = result.shared_secret;
        document.getElementById('kex-shared-result').style.display = 'block';
        showSuccess('Shared secret computed successfully!');
    } catch (error) {
        console.error('Shared secret computation failed:', error);
    }
}