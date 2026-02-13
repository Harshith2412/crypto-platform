// Main JavaScript file for common functions

// API Base URL
const API_BASE = window.location.origin;

// Show loading indicator
function showLoading() {
    document.getElementById('loading').style.display = 'flex';
}

// Hide loading indicator
function hideLoading() {
    document.getElementById('loading').style.display = 'none';
}

// Copy to clipboard
function copyToClipboard(elementId) {
    const element = document.getElementById(elementId);
    element.select();
    document.execCommand('copy');
    
    // Show feedback
    const btn = event.target;
    const originalText = btn.textContent;
    btn.textContent = '✓ Copied!';
    btn.style.background = '#10b981';
    
    setTimeout(() => {
        btn.textContent = originalText;
        btn.style.background = '';
    }, 2000);
}

// Show error message
function showError(message) {
    alert('Error: ' + message);
}

// Show success message
function showSuccess(message) {
    alert('Success: ' + message);
}

// Make API request
async function apiRequest(endpoint, method = 'POST', data = null) {
    try {
        showLoading();
        
        const options = {
            method: method,
            headers: {
                'Content-Type': 'application/json'
            }
        };
        
        if (data) {
            options.body = JSON.stringify(data);
        }
        
        const response = await fetch(API_BASE + endpoint, options);
        const result = await response.json();
        
        hideLoading();
        
        if (!response.ok) {
            throw new Error(result.error || 'Request failed');
        }
        
        return result;
    } catch (error) {
        hideLoading();
        showError(error.message);
        throw error;
    }
}

// Toggle section visibility
function toggleSection(sectionId) {
    const sections = document.querySelectorAll('.algorithm-section');
    sections.forEach(section => {
        section.style.display = 'none';
    });
    
    document.getElementById(sectionId).style.display = 'block';
}

// Event listeners for encryption type selection
document.addEventListener('DOMContentLoaded', function() {
    // Encryption page
    const encTypeRadios = document.querySelectorAll('input[name="encType"]');
    if (encTypeRadios.length > 0) {
        encTypeRadios.forEach(radio => {
            radio.addEventListener('change', function() {
                if (this.value === 'symmetric') {
                    toggleSection('symmetric-section');
                } else if (this.value === 'asymmetric') {
                    toggleSection('asymmetric-section');
                } else if (this.value === 'pqc') {
                    toggleSection('pqc-section');
                }
            });
        });
    }
    
    // Decryption page
    const decTypeRadios = document.querySelectorAll('input[name="decType"]');
    if (decTypeRadios.length > 0) {
        decTypeRadios.forEach(radio => {
            radio.addEventListener('change', function() {
                if (this.value === 'symmetric') {
                    toggleSection('symmetric-dec-section');
                } else if (this.value === 'asymmetric') {
                    toggleSection('asymmetric-dec-section');
                } else if (this.value === 'pqc') {
                    toggleSection('pqc-dec-section');
                }
            });
        });
    }
});