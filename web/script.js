const apiBaseUrl = 'http://localhost:5000';
const verifyBtn = document.getElementById('verifyBtn');
const newsInput = document.getElementById('newsInput');
const resultArea = document.getElementById('resultArea');
const loader = document.getElementById('loader');
const apiStatusDot = document.querySelector('.pulse-dot');
const apiStatusText = document.getElementById('apiStatus');

// Check API status on load
async function checkStatus() {
    try {
        const response = await fetch(`${apiBaseUrl}/status`);
        const data = await response.json();
        if (data.status === 'online') {
            apiStatusDot.classList.add('online');
            apiStatusText.innerText = 'API Online';
        }
    } catch (error) {
        console.error('API is offline');
    }
}

checkStatus();

verifyBtn.addEventListener('click', async () => {
    const text = newsInput.value.trim();
    if (!text) {
        alert('Please enter some text to verify.');
        return;
    }

    if (text.length < 50) {
        alert('The text is too short for a reliable analysis. Please provide at least 50 characters.');
        return;
    }

    // Reset UI
    resultArea.classList.add('hidden');
    loader.classList.remove('hidden');
    verifyBtn.disabled = true;

    try {
        const response = await fetch(`${apiBaseUrl}/predict`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ text })
        });

        const data = await response.json();

        if (data.error) {
            alert(data.error);
        } else {
            showResult(data);
        }
    } catch (error) {
        alert('Could not connect to the backend server. Make sure it is running.');
    } finally {
        loader.classList.add('hidden');
        verifyBtn.disabled = false;
    }
});

function showResult(data) {
    const label = document.getElementById('label');
    const confidence = document.getElementById('confidence');
    const probBar = document.getElementById('probBar');
    const resultMsg = document.getElementById('resultMsg');

    label.innerText = data.label;
    label.className = `badge ${data.label.toLowerCase()}`;

    confidence.innerText = `${(data.confidence * 100).toFixed(1)}% Confidence`;

    probBar.className = `progress-bar ${data.label.toLowerCase()}`;
    // Use requestAnimationFrame for smoother performance
    probBar.style.width = '0%';
    requestAnimationFrame(() => {
        setTimeout(() => {
            probBar.style.width = `${data.confidence * 100}%`;
        }, 50);
    });

    resultMsg.innerText = data.label === 'REAL'
        ? "This article appears to be genuine based on our deep learning analysis."
        : "Significant patterns of misinformation detected. Exercise caution with this content.";

    resultArea.classList.remove('hidden');
}
