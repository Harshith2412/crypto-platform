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