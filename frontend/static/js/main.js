document.addEventListener('DOMContentLoaded', () => {
    const newsInput = document.getElementById('newsInput');
    const analyzeBtn = document.getElementById('analyzeBtn');
    const clearBtn = document.getElementById('clearBtn');
    const resultSection = document.getElementById('resultSection');
    const veracityLabel = document.getElementById('veracityLabel');
    const veracityIcon = document.getElementById('veracityIcon');
    const confidenceFill = document.getElementById('confidenceFill');
    const confidenceText = document.getElementById('confidenceText');
    const btnText = analyzeBtn.querySelector('.btn-text');
    const loader = analyzeBtn.querySelector('.loader-spinner');

    analyzeBtn.addEventListener('click', async () => {
        const text = newsInput.value.trim();
        if (!text) {
            alert('Please enter some text to analyze.');
            return;
        }

        // UI Loading State
        setLoading(true);
        resultSection.classList.add('hidden');

        try {
            const response = await fetch('/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ text })
            });

            const data = await response.json();

            if (response.ok) {
                displayResult(data);
            } else {
                alert('Error: ' + data.error);
            }
        } catch (error) {
            alert('An error occurred while connecting to the server.');
            console.error(error);
        } finally {
            setLoading(false);
        }
    });

    clearBtn.addEventListener('click', () => {
        newsInput.value = '';
        resultSection.classList.add('hidden');
        resetResultStyles();
    });

    function setLoading(isLoading) {
        analyzeBtn.disabled = isLoading;
        if (isLoading) {
            btnText.classList.add('hidden');
            loader.classList.remove('hidden');
        } else {
            btnText.classList.remove('hidden');
            loader.classList.add('hidden');
        }
    }

    function displayResult(data) {
        resultSection.classList.remove('hidden');
        resetResultStyles();

        const prediction = data.prediction.toUpperCase(); // "REAL" or "FAKE"
        veracityLabel.textContent = prediction;
        confidenceText.textContent = data.confidence;

        // Remove % and convert to width
        const percentage = parseFloat(data.confidence);
        // Animate width
        setTimeout(() => {
            confidenceFill.style.width = percentage + '%';
        }, 100);

        if (prediction === 'FAKE') {
            veracityIcon.innerHTML = '<i class="fas fa-exclamation-triangle"></i>';
            document.querySelector('.veracity-indicator').classList.add('is-fake');
            document.querySelector('.confidence-meter').classList.add('is-fake');
        } else {
            veracityIcon.innerHTML = '<i class="fas fa-check-circle"></i>';
            document.querySelector('.veracity-indicator').classList.add('is-real');
            document.querySelector('.confidence-meter').classList.add('is-real');
        }
    }

    function resetResultStyles() {
        const indicator = document.querySelector('.veracity-indicator');
        const meter = document.querySelector('.confidence-meter');
        indicator.classList.remove('is-fake', 'is-real');
        meter.classList.remove('is-fake', 'is-real');
        confidenceFill.style.width = '0%';
    }
});
