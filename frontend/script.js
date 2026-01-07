document.addEventListener('DOMContentLoaded', () => {
    const analyzeBtn = document.getElementById('analyzeBtn');
    const clearBtn = document.getElementById('clearBtn');
    const newsInput = document.getElementById('newsInput');
    const resultSection = document.getElementById('resultSection');
    const statusIcon = document.getElementById('statusIcon');
    const predictionResult = document.getElementById('predictionResult');
    const confidenceText = document.getElementById('confidenceText');
    const resultCard = resultSection.querySelector('.result-card');

    const API_URL = "http://127.0.0.1:8000";

    analyzeBtn.addEventListener('click', async () => {
        const text = newsInput.value.trim();
        if (!text) return;

        // UI Loading State
        analyzeBtn.classList.add('loading');
        resultSection.classList.add('hidden');

        try {
            const response = await fetch(`${API_URL}/predict`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ text: text })
            });

            const data = await response.json();

            if (data.status === 'success' || data.prediction) {
                showResult(data.prediction);
            } else {
                alert('Error processing request');
            }

        } catch (error) {
            console.error('Error:', error);
            alert('Failed to connect to the server. Make sure the backend is running.');
        } finally {
            analyzeBtn.classList.remove('loading');
        }
    });

    clearBtn.addEventListener('click', () => {
        newsInput.value = '';
        resultSection.classList.add('hidden');
    });

    function showResult(prediction) {
        resultSection.classList.remove('hidden');
        resultSection.classList.remove('d-none'); // Ensure d-none is removed if present

        // Reset classes
        resultCard.classList.remove('real-news', 'fake-news');

        if (prediction === 'REAL') {
            resultCard.classList.add('real-news');
            predictionResult.textContent = 'Real News';
            confidenceText.textContent = 'Our AI analysis indicates this content is likely authentic and trustworthy.';
        } else {
            resultCard.classList.add('fake-news');
            predictionResult.textContent = 'Fake News';
            confidenceText.textContent = 'Flagged: This content shows patterns commonly associated with misinformation.';
        }
    }
});
