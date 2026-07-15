// Global state
const state = {
    isGenerating: false,
    sessionHistory: []
};

// DOM Elements
const elements = {
    userPrompt: document.getElementById('user-prompt'),
    submitBtn: document.getElementById('submit-btn'),
    responseSection: document.getElementById('response-section'),
    responseText: document.getElementById('response-text'),
    responseTechnique: document.getElementById('response-technique'),
    responseModel: document.getElementById('response-model'),
    responseSection: document.getElementById('response-section'),
    temperatureSlider: document.getElementById('temperature-slider'),
    tempValue: document.getElementById('temp-value'),
    modelSelect: document.getElementById('model-select'),
    techniqueSelect: document.getElementById('technique-select'),
    techniqueDescription: document.getElementById('technique-description'),
    charCount: document.getElementById('char-count'),
    statusIcon: document.getElementById('status-icon'),
    statusText: document.getElementById('status-text'),
    historyContainer: document.getElementById('history-container'),
    clearHistoryBtn: document.getElementById('clear-history-btn'),
    copyBtn: document.getElementById('copy-btn'),
    saveBtn: document.getElementById('save-btn'),
    keyPointsSection: document.getElementById('key-points-section'),
    keyPointsList: document.getElementById('key-points-list'),
    errorAlert: document.getElementById('error-alert'),
    successAlert: document.getElementById('success-alert'),
    processingTime: document.getElementById('processing-time'),
    processingTimeValue: document.getElementById('processing-time-value'),
};

// Initialize on page load
document.addEventListener('DOMContentLoaded', () => {
    initializeEventListeners();
    checkLLMStatus();
    loadModels();
    loadSessionHistory();
});

// Event Listeners
function initializeEventListeners() {
    elements.submitBtn.addEventListener('click', handleGenerateResponse);
    elements.userPrompt.addEventListener('input', updateCharCount);
    elements.temperatureSlider.addEventListener('input', updateTemperatureDisplay);
    elements.techniqueSelect.addEventListener('change', updateTechniqueDescription);
    elements.clearHistoryBtn.addEventListener('click', clearSessionHistory);
    elements.copyBtn.addEventListener('click', copyResponseToClipboard);
    elements.saveBtn.addEventListener('click', saveResponseToFile);
    
    // Alert close buttons
    document.querySelectorAll('.alert-close').forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.target.closest('.alert').style.display = 'none';
        });
    });

    // Allow Enter key to submit (Ctrl+Enter)
    elements.userPrompt.addEventListener('keydown', (e) => {
        if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
            handleGenerateResponse();
        }
    });
}

// Check LLM Service Status
async function checkLLMStatus() {
    try {
        const response = await fetch('/api/health');
        const data = await response.json();
        
        if (data.status === 'healthy') {
            elements.statusIcon.classList.add('healthy');
            elements.statusIcon.classList.remove('unavailable');
            elements.statusText.textContent = '🟢 LLM Service Connected';
        } else {
            elements.statusIcon.classList.add('unavailable');
            elements.statusIcon.classList.remove('healthy');
            elements.statusText.textContent = '🔴 LLM Service Unavailable';
            showAlert('Warning: LLM service is not running. Start Ollama to use this app.', 'error');
        }
    } catch (error) {
        elements.statusIcon.classList.add('unavailable');
        elements.statusText.textContent = '🔴 Connection Error';
        console.error('Error checking LLM status:', error);
    }
}

// Load Available Models
async function loadModels() {
    try {
        const response = await fetch('/api/models');
        const data = await response.json();
        
        // Clear existing options
        elements.modelSelect.innerHTML = '';
        
        if (data.models.length > 0) {
            data.models.forEach(model => {
                const option = document.createElement('option');
                option.value = model;
                option.textContent = model;
                if (model === data.default_model) {
                    option.selected = true;
                }
                elements.modelSelect.appendChild(option);
            });
        } else {
            const option = document.createElement('option');
            option.value = '';
            option.textContent = 'No models available. Install one with: ollama pull llama2';
            elements.modelSelect.appendChild(option);
        }
    } catch (error) {
        console.error('Error loading models:', error);
        const option = document.createElement('option');
        option.value = '';
        option.textContent = 'Error loading models';
        elements.modelSelect.appendChild(option);
    }
}

// Update Character Count
function updateCharCount() {
    const count = elements.userPrompt.value.length;
    elements.charCount.textContent = count;
    
    if (count > 10000) {
        elements.userPrompt.value = elements.userPrompt.value.substring(0, 10000);
        elements.charCount.textContent = '10000';
    }
}

// Update Temperature Display
function updateTemperatureDisplay() {
    elements.tempValue.textContent = elements.temperatureSlider.value;
}

// Update Technique Description
async function updateTechniqueDescription() {
    const technique = elements.techniqueSelect.value;
    try {
        const response = await fetch(`/api/technique/${technique}`);
        const data = await response.json();
        elements.techniqueDescription.innerHTML = `<p><strong>${data.technique.toUpperCase()}</strong>: ${data.description}</p>`;
    } catch (error) {
        console.error('Error updating technique description:', error);
    }
}

// Handle Generate Response
async function handleGenerateResponse() {
    const prompt = elements.userPrompt.value.trim();
    
    if (!prompt) {
        showAlert('Please enter a prompt', 'error');
        return;
    }
    
    if (state.isGenerating) {
        return;
    }
    
    state.isGenerating = true;
    elements.submitBtn.disabled = true;
    document.querySelector('.btn-text').style.display = 'none';
    document.querySelector('.btn-loader').style.display = 'inline';
    
    const startTime = Date.now();
    
    try {
        const response = await fetch('/api/generate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                prompt: prompt,
                technique: elements.techniqueSelect.value,
                model: elements.modelSelect.value,
                temperature: parseFloat(elements.temperatureSlider.value)
            })
        });
        
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.error || 'Failed to generate response');
        }
        
        if (!data.success) {
            throw new Error(data.error || 'Generation failed');
        }
        
        // Calculate processing time
        const processingTime = ((Date.now() - startTime) / 1000).toFixed(2);
        
        // Display response
        displayResponse(data, processingTime);
        
        // Add to history
        addToHistory({
            prompt: prompt,
            technique: data.technique,
            model: data.model,
            response: data.response,
            timestamp: new Date().toISOString()
        });
        
        showAlert('Response generated successfully!', 'success');
        
    } catch (error) {
        console.error('Error generating response:', error);
        showAlert(error.message || 'An error occurred while generating the response', 'error');
    } finally {
        state.isGenerating = false;
        elements.submitBtn.disabled = false;
        document.querySelector('.btn-text').style.display = 'inline';
        document.querySelector('.btn-loader').style.display = 'none';
    }
}

// Display Response
function displayResponse(data, processingTime) {
    elements.responseText.textContent = data.response;
    elements.responseTechnique.textContent = data.technique;
    elements.responseModel.textContent = data.model;
    elements.processingTimeValue.textContent = processingTime + 's';
    elements.processingTime.style.display = 'flex';
    
    // Display key points if available
    if (data.key_points && data.key_points.length > 0) {
        elements.keyPointsList.innerHTML = '';
        data.key_points.forEach(point => {
            const li = document.createElement('li');
            li.textContent = point;
            elements.keyPointsList.appendChild(li);
        });
        elements.keyPointsSection.style.display = 'block';
    } else {
        elements.keyPointsSection.style.display = 'none';
    }
    
    elements.responseSection.style.display = 'block';
    elements.responseSection.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

// Add to History
function addToHistory(item) {
    state.sessionHistory.unshift(item);
    renderHistory();
}

// Render History
function renderHistory() {
    if (state.sessionHistory.length === 0) {
        elements.historyContainer.innerHTML = '<p class="empty-state">No history yet. Try generating a response!</p>';
        return;
    }
    
    elements.historyContainer.innerHTML = state.sessionHistory.map((item, index) => `
        <div class="history-item" onclick="loadHistoryItem(${index})">
            <div class="history-item-header">
                <span class="history-item-technique">${item.technique.toUpperCase()}</span>
                <span class="history-item-timestamp">${new Date(item.timestamp).toLocaleTimeString()}</span>
            </div>
            <div class="history-item-prompt"><strong>Q:</strong> ${escapeHtml(item.prompt.substring(0, 100))}${item.prompt.length > 100 ? '...' : ''}</div>
            <div class="history-item-preview">${escapeHtml(item.response.substring(0, 150))}...</div>
        </div>
    `).join('');
}

// Load History Item
function loadHistoryItem(index) {
    const item = state.sessionHistory[index];
    elements.userPrompt.value = item.prompt;
    elements.techniqueSelect.value = item.technique;
    updateCharCount();
    updateTechniqueDescription();
    
    // Display the response
    displayResponse({
        response: item.response,
        technique: item.technique,
        model: item.model,
        key_points: []
    }, '');
    
    showAlert('Loaded from history', 'success');
}

// Load Session History from Server
async function loadSessionHistory() {
    try {
        const response = await fetch('/api/history');
        const data = await response.json();
        
        if (data.history && data.history.length > 0) {
            state.sessionHistory = data.history.map(item => ({
                prompt: item.user_prompt,
                technique: item.technique,
                model: item.model,
                response: item.response,
                timestamp: item.timestamp
            }));
            renderHistory();
        }
    } catch (error) {
        console.error('Error loading session history:', error);
    }
}

// Clear Session History
async function clearSessionHistory() {
    if (confirm('Are you sure you want to clear all history?')) {
        try {
            const response = await fetch('/api/history/clear', { method: 'POST' });
            const data = await response.json();
            
            if (data.success) {
                state.sessionHistory = [];
                renderHistory();
                showAlert('History cleared', 'success');
            }
        } catch (error) {
            console.error('Error clearing history:', error);
            showAlert('Error clearing history', 'error');
        }
    }
}

// Copy Response to Clipboard
function copyResponseToClipboard() {
    const text = elements.responseText.textContent;
    navigator.clipboard.writeText(text).then(() => {
        showAlert('Response copied to clipboard!', 'success');
    }).catch(err => {
        console.error('Error copying to clipboard:', err);
        showAlert('Failed to copy to clipboard', 'error');
    });
}

// Save Response to File
function saveResponseToFile() {
    const timestamp = new Date().toISOString().replace(/[:.]/g, '-').substring(0, 19);
    const filename = `response_${timestamp}.txt`;
    
    const content = `Constraint-Based Problem Solver - Response
=====================================
Generated: ${new Date().toLocaleString()}
Technique: ${elements.responseTechnique.textContent}
Model: ${elements.responseModel.textContent}

User Prompt:
${elements.userPrompt.value}

Response:
${elements.responseText.textContent}
`;
    
    const element = document.createElement('a');
    element.setAttribute('href', 'data:text/plain;charset=utf-8,' + encodeURIComponent(content));
    element.setAttribute('download', filename);
    element.style.display = 'none';
    document.body.appendChild(element);
    element.click();
    document.body.removeChild(element);
    
    showAlert(`Response saved as ${filename}`, 'success');
}

// Show Alert
function showAlert(message, type = 'info') {
    const alert = type === 'error' ? elements.errorAlert : elements.successAlert;
    alert.querySelector('.alert-text').textContent = message;
    alert.classList.add('show');
    alert.style.display = 'flex';
    
    setTimeout(() => {
        alert.classList.remove('show');
        alert.style.display = 'none';
    }, 4000);
}

// Utility Functions
function escapeHtml(text) {
    const map = {
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#039;'
    };
    return text.replace(/[&<>"']/g, m => map[m]);
}

// Refresh status every 30 seconds
setInterval(checkLLMStatus, 30000);
