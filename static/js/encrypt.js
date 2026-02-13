// Symmetric Encryption
async function encryptSymmetric() {
    const plaintext = document.getElementById('sym-plaintext').value;
    const algorithm = document.getElementById('sym-algorithm').value;
    const key = document.getElementById('sym-key').value;
    
    if (!plaintext) {
        showError('Please enter plaintext');
        return;
    }
    
    const data = { plaintext, algorithm };
    if (key) data.key = key;
    
    try {
        const result = await apiRequest('/api/encrypt/symmetric', 'POST', data);
        
        document.getElementById('sym-ciphertext').value = result.ciphertext;
        document.getElementById('sym-key-result').value = result.key;
        document.getElementById('sym-nonce').value = result.nonce;
        document.getElementById('sym-result').style.display = 'block';
    } catch (error) {
        console.error('Encryption failed:', error);
    }
}

// Asymmetric Keypair Generation
async function generateAsymmetricKeypair() {
    const algorithm = document.getElementById('asym-algorithm').value;
    
    try {
        const result = await apiRequest('/api/keypair/asymmetric', 'POST', { algorithm });
        
        document.getElementById('asym-public-key').value = result.public_key;
        document.getElementById('asym-private-key').value = result.private_key;
        document.getElementById('asym-public-key-input').value = result.public_key;
        document.getElementById('asym-keypair').style.display = 'block';
        showSuccess('Keypair generated successfully!');
    } catch (error) {
        console.error('Keypair generation failed:', error);
    }
}

// Asymmetric Encryption
async function encryptAsymmetric() {
    const plaintext = document.getElementById('asym-plaintext').value;
    const public_key = document.getElementById('asym-public-key-input').value;
    
    if (!plaintext || !public_key) {
        showError('Please enter plaintext and public key');
        return;
    }
    
    try {
        const result = await apiRequest('/api/encrypt/asymmetric', 'POST', { plaintext, public_key });
        
        document.getElementById('asym-ciphertext').value = result.ciphertext;
        document.getElementById('asym-result').style.display = 'block';
    } catch (error) {
        console.error('Encryption failed:', error);
    }
}

// PQC Keypair Generation
async function generatePQCKeypair() {
    const variant = document.getElementById('pqc-variant').value;
    
    try {
        const result = await apiRequest('/api/keypair/pqc', 'POST', { algorithm: 'mlkem', variant });
        
        document.getElementById('pqc-public-key').value = result.public_key;
        document.getElementById('pqc-private-key').value = result.private_key;
        document.getElementById('pqc-public-key-input').value = result.public_key;
        document.getElementById('pqc-keypair').style.display = 'block';
        showSuccess('PQC Keypair generated successfully!');
    } catch (error) {
        console.error('Keypair generation failed:', error);
    }
}

// PQC Encapsulation
async function encapsulatePQC() {
    const public_key = document.getElementById('pqc-public-key-input').value;
    
    if (!public_key) {
        showError('Please enter public key');
        return;
    }
    
    try {
        const result = await apiRequest('/api/pqc/encapsulate', 'POST', { public_key });
        
        document.getElementById('pqc-ciphertext').value = result.ciphertext;
        document.getElementById('pqc-shared-secret').value = result.shared_secret;
        document.getElementById('pqc-result').style.display = 'block';
    } catch (error) {
        console.error('Encapsulation failed:', error);
    }
}