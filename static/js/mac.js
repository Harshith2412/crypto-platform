// MAC (Message Authentication Code) JavaScript - HMAC and CMAC

async function generateMAC() {
    const message = document.getElementById('mac-message').value;
    const algorithm = document.getElementById('mac-algorithm').value;
    const key = document.getElementById('mac-key') ? document.getElementById('mac-key').value : null;
    
    if (!message) {
        showError('Please enter a message');
        return;
    }
    
    try {
        const data = { message, algorithm };
        if (key) {
            data.key = key;
        }
        
        const result = await apiRequest('/api/mac/generate', 'POST', data);
        
        const resultDiv = document.getElementById('mac-result');
        resultDiv.innerHTML = `
            <div class="result-section">
                <h4>MAC Generated:</h4>
                <div class="result-item">
                    <label>Algorithm: ${result.algorithm}</label>
                </div>
                <div class="result-item">
                    <label>MAC:</label>
                    <input type="text" class="form-control" id="mac-output" value="${result.mac}" readonly>
                    <button onclick="copyToClipboard('mac-output')" class="btn btn-sm">Copy</button>
                </div>
                <div class="result-item">
                    <label>Key (Keep this secure!):</label>
                    <input type="text" class="form-control" id="mac-key-output" value="${result.key}" readonly>
                    <button onclick="copyToClipboard('mac-key-output')" class="btn btn-sm">Copy</button>
                </div>
                <p style="margin-top: 1rem; font-size: 0.9rem; color: #666;">
                    <strong>Note:</strong> Store the key securely. You'll need it to verify the MAC later.
                </p>
                <div style="margin-top: 2rem;">
                    <h4>Verify MAC:</h4>
                    <div class="form-group">
                        <label>Message:</label>
                        <textarea id="verify-mac-message" class="form-control" rows="4" placeholder="Enter message...">${message}</textarea>
                    </div>
                    <div class="form-group">
                        <label>MAC:</label>
                        <input type="text" id="verify-mac-value" class="form-control" placeholder="Paste MAC here..." value="${result.mac}">
                    </div>
                    <div class="form-group">
                        <label>Key:</label>
                        <input type="text" id="verify-mac-key" class="form-control" placeholder="Paste key here..." value="${result.key}">
                    </div>
                    <button onclick="verifyMAC('${algorithm}')" class="btn btn-secondary">Verify MAC</button>
                    <div id="mac-verify-result" style="display:none; margin-top:1rem;">
                        <div class="alert" id="mac-verify-alert"></div>
                    </div>
                </div>
            </div>
        `;
        resultDiv.style.display = 'block';
        showSuccess('MAC generated successfully!');
    } catch (error) {
        console.error('MAC generation failed:', error);
    }
}

async function verifyMAC(algorithm) {
    const message = document.getElementById('verify-mac-message').value;
    const mac = document.getElementById('verify-mac-value').value;
    const key = document.getElementById('verify-mac-key').value;
    
    if (!message || !mac || !key) {
        showError('Please enter message, MAC, and key');
        return;
    }
    
    try {
        const result = await apiRequest('/api/mac/verify', 'POST', {
            algorithm,
            message,
            mac,
            key
        });
        
        const alertDiv = document.getElementById('mac-verify-alert');
        if (result.valid) {
            alertDiv.className = 'alert alert-success';
            alertDiv.innerHTML = '✓ MAC is VALID! The message is authentic and hasn\'t been modified.';
        } else {
            alertDiv.className = 'alert alert-danger';
            alertDiv.innerHTML = '✗ MAC is INVALID! The message may have been tampered with.';
        }
        
        document.getElementById('mac-verify-result').style.display = 'block';
    } catch (error) {
        console.error('MAC verification failed:', error);
    }
}