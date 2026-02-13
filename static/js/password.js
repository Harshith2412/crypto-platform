// Password Hashing JavaScript - bcrypt, Argon2, PBKDF2

async function hashPassword() {
    const password = document.getElementById('pwd-input').value;
    const algorithm = document.getElementById('pwd-algorithm').value;
    
    if (!password) {
        showError('Please enter a password');
        return;
    }
    
    try {
        const data = { password, algorithm };
        
        // Add algorithm-specific parameters
        if (algorithm === 'bcrypt') {
            data.rounds = document.getElementById('pwd-rounds') ? 
                parseInt(document.getElementById('pwd-rounds').value) : 12;
        } else if (algorithm === 'pbkdf2') {
            data.iterations = document.getElementById('pwd-iterations') ? 
                parseInt(document.getElementById('pwd-iterations').value) : 100000;
        }
        
        const result = await apiRequest('/api/password/hash', 'POST', data);
        
        let extraInfo = '';
        if (result.salt) {
            extraInfo = `
                <div class="result-item">
                    <label>Salt:</label>
                    <input type="text" class="form-control" id="pwd-salt-output" value="${result.salt}" readonly>
                    <button onclick="copyToClipboard('pwd-salt-output')" class="btn btn-sm">Copy</button>
                </div>
            `;
        }
        if (result.iterations) {
            extraInfo += `
                <div class="result-item">
                    <label>Iterations: ${result.iterations}</label>
                </div>
            `;
        }
        if (result.rounds) {
            extraInfo += `
                <div class="result-item">
                    <label>Rounds: ${result.rounds}</label>
                </div>
            `;
        }
        
        const resultDiv = document.getElementById('pwd-result');
        resultDiv.innerHTML = `
            <div class="result-section">
                <h4>Password Hash Generated:</h4>
                <div class="result-item">
                    <label>Algorithm: ${result.algorithm}</label>
                </div>
                <div class="result-item">
                    <label>Password Hash:</label>
                    <textarea class="form-control" id="pwd-hash-output" rows="3" readonly>${result.hash}</textarea>
                    <button onclick="copyToClipboard('pwd-hash-output')" class="btn btn-sm">Copy</button>
                </div>
                ${extraInfo}
                <div class="alert alert-info" style="margin-top: 1rem;">
                    <strong>Security Note:</strong> Store this hash in your database. Never store plain passwords!
                </div>
                <div style="margin-top: 2rem;">
                    <h4>Verify Password:</h4>
                    <div class="form-group">
                        <label>Password to Verify:</label>
                        <input type="password" id="verify-pwd-input" class="form-control" placeholder="Enter password to verify...">
                    </div>
                    <div class="form-group">
                        <label>Password Hash:</label>
                        <textarea id="verify-pwd-hash" class="form-control" rows="3" placeholder="Paste hash here...">${result.hash}</textarea>
                    </div>
                    ${result.salt ? `
                    <div class="form-group">
                        <label>Salt:</label>
                        <input type="text" id="verify-pwd-salt" class="form-control" value="${result.salt}">
                    </div>` : ''}
                    ${result.iterations ? `
                    <input type="hidden" id="verify-pwd-iterations" value="${result.iterations}">` : ''}
                    <button onclick="verifyPassword('${algorithm}')" class="btn btn-secondary">Verify Password</button>
                    <div id="pwd-verify-result" style="display:none; margin-top:1rem;">
                        <div class="alert" id="pwd-verify-alert"></div>
                    </div>
                </div>
            </div>
        `;
        resultDiv.style.display = 'block';
        showSuccess('Password hashed successfully!');
    } catch (error) {
        console.error('Password hashing failed:', error);
    }
}

async function verifyPassword(algorithm) {
    const password = document.getElementById('verify-pwd-input').value;
    const hash = document.getElementById('verify-pwd-hash').value;
    
    if (!password || !hash) {
        showError('Please enter password and hash');
        return;
    }
    
    try {
        const data = {
            algorithm,
            password,
            hash
        };
        
        // Add algorithm-specific parameters
        if (algorithm === 'pbkdf2') {
            const salt = document.getElementById('verify-pwd-salt');
            const iterations = document.getElementById('verify-pwd-iterations');
            if (salt) data.salt = salt.value;
            if (iterations) data.iterations = parseInt(iterations.value);
        }
        
        const result = await apiRequest('/api/password/verify', 'POST', data);
        
        const alertDiv = document.getElementById('pwd-verify-alert');
        if (result.valid) {
            alertDiv.className = 'alert alert-success';
            alertDiv.innerHTML = '✓ Password is CORRECT! Authentication successful.';
        } else {
            alertDiv.className = 'alert alert-danger';
            alertDiv.innerHTML = '✗ Password is INCORRECT! Authentication failed.';
        }
        
        document.getElementById('pwd-verify-result').style.display = 'block';
    } catch (error) {
        console.error('Password verification failed:', error);
    }
}