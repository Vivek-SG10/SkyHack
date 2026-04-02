/* ═══════════════════════════════════════════════
   CricketAI — Frontend Logic
   Handles upload, API calls, and result rendering
   ═══════════════════════════════════════════════ */

document.addEventListener('DOMContentLoaded', () => {
    // ─── DOM Elements ───
    const uploadZone = document.getElementById('uploadZone');
    const fileInput = document.getElementById('fileInput');
    const previewContainer = document.getElementById('previewContainer');
    const previewImage = document.getElementById('previewImage');
    const removeBtn = document.getElementById('removeBtn');
    const analyzeBtn = document.getElementById('analyzeBtn');
    const btnText = analyzeBtn.querySelector('.btn-text');
    const btnLoader = document.getElementById('btnLoader');
    const resultsPlaceholder = document.getElementById('resultsPlaceholder');
    const resultsContent = document.getElementById('resultsContent');
    const annotatedSection = document.getElementById('annotatedSection');
    const errorToast = document.getElementById('errorToast');
    const toastMessage = document.getElementById('toastMessage');
    const bgParticles = document.getElementById('bgParticles');

    let selectedFile = null;

    // ─── Background Particles ───
    function createParticles() {
        for (let i = 0; i < 30; i++) {
            const particle = document.createElement('div');
            particle.className = 'particle';
            particle.style.left = Math.random() * 100 + '%';
            particle.style.animationDelay = Math.random() * 8 + 's';
            particle.style.animationDuration = (6 + Math.random() * 6) + 's';
            particle.style.width = (2 + Math.random() * 3) + 'px';
            particle.style.height = particle.style.width;
            bgParticles.appendChild(particle);
        }
    }
    createParticles();

    // ─── Upload Handlers ───
    uploadZone.addEventListener('click', () => fileInput.click());

    uploadZone.addEventListener('dragover', (e) => {
        e.preventDefault();
        uploadZone.classList.add('drag-over');
    });

    uploadZone.addEventListener('dragleave', () => {
        uploadZone.classList.remove('drag-over');
    });

    uploadZone.addEventListener('drop', (e) => {
        e.preventDefault();
        uploadZone.classList.remove('drag-over');
        const files = e.dataTransfer.files;
        if (files.length > 0 && files[0].type.startsWith('image/')) {
            handleFile(files[0]);
        }
    });

    fileInput.addEventListener('change', (e) => {
        if (e.target.files.length > 0) {
            handleFile(e.target.files[0]);
        }
    });

    function handleFile(file) {
        selectedFile = file;
        const reader = new FileReader();
        reader.onload = (e) => {
            previewImage.src = e.target.result;
            uploadZone.classList.add('hidden');
            previewContainer.classList.remove('hidden');
            analyzeBtn.classList.remove('hidden');
        };
        reader.readAsDataURL(file);
    }

    removeBtn.addEventListener('click', () => {
        resetUpload();
    });

    function resetUpload() {
        selectedFile = null;
        fileInput.value = '';
        previewContainer.classList.add('hidden');
        analyzeBtn.classList.add('hidden');
        uploadZone.classList.remove('hidden');
        resultsContent.classList.add('hidden');
        resultsPlaceholder.classList.remove('hidden');
        annotatedSection.classList.add('hidden');
    }

    // ─── Analyze ───
    analyzeBtn.addEventListener('click', async () => {
        if (!selectedFile) return;

        // Show loader
        analyzeBtn.disabled = true;
        btnText.textContent = 'Analyzing...';
        btnLoader.classList.remove('hidden');

        try {
            const formData = new FormData();
            formData.append('image', selectedFile);

            const response = await fetch('/api/analyze', {
                method: 'POST',
                body: formData
            });

            const data = await response.json();

            if (!response.ok) {
                showToast(data.error || 'Analysis failed');
                return;
            }

            renderResults(data);

        } catch (err) {
            showToast('Network error — please check if the server is running');
            console.error(err);
        } finally {
            analyzeBtn.disabled = false;
            btnText.textContent = 'Analyze Stance';
            btnLoader.classList.add('hidden');
        }
    });

    // ─── Render Results ───
    function renderResults(data) {
        resultsPlaceholder.classList.add('hidden');
        resultsContent.classList.remove('hidden');

        // ML Prediction
        const predCard = document.getElementById('predictionCard');
        const predTitle = document.getElementById('predictionTitle');
        const confBadge = document.getElementById('confidenceBadge');
        const probBars = document.getElementById('probabilityBars');

        if (data.ml_prediction) {
            const ml = data.ml_prediction;
            predTitle.textContent = ml.title;
            confBadge.textContent = (ml.confidence * 100).toFixed(1) + '%';

            // Set severity class
            predCard.className = 'prediction-card';
            predCard.classList.add('severity-' + ml.severity);

            // Confidence badge color
            if (ml.severity === 'good') {
                confBadge.style.background = 'rgba(34, 197, 94, 0.15)';
                confBadge.style.color = '#22c55e';
            } else if (ml.severity === 'high') {
                confBadge.style.background = 'rgba(239, 68, 68, 0.15)';
                confBadge.style.color = '#ef4444';
            } else {
                confBadge.style.background = 'rgba(245, 158, 11, 0.15)';
                confBadge.style.color = '#f59e0b';
            }

            // Probability bars
            probBars.innerHTML = '';
            if (ml.all_probabilities) {
                const sorted = Object.entries(ml.all_probabilities)
                    .sort((a, b) => b[1] - a[1]);

                sorted.forEach(([label, prob], i) => {
                    const row = document.createElement('div');
                    row.className = 'prob-row';
                    row.innerHTML = `
                        <span class="prob-label">${formatLabel(label)}</span>
                        <div class="prob-bar-track">
                            <div class="prob-bar-fill" style="transition-delay: ${i * 0.15}s"></div>
                        </div>
                        <span class="prob-value">${(prob * 100).toFixed(1)}%</span>
                    `;
                    probBars.appendChild(row);

                    // Animate bar fill
                    requestAnimationFrame(() => {
                        setTimeout(() => {
                            row.querySelector('.prob-bar-fill').style.width = (prob * 100) + '%';
                        }, 50);
                    });
                });
            }
        } else {
            predTitle.textContent = 'Rule-Based Analysis Only';
            confBadge.textContent = 'N/A';
            probBars.innerHTML = '<p style="font-size:0.8rem;color:var(--text-muted)">ML model not loaded — showing rule-based analysis</p>';
        }

        // Issues
        const issuesList = document.getElementById('issuesList');
        issuesList.innerHTML = '';
        if (data.rule_analysis) {
            data.rule_analysis.forEach((issue, i) => {
                const item = document.createElement('div');
                item.className = `issue-item severity-${issue.severity}`;
                item.style.animationDelay = `${i * 0.1}s`;
                item.innerHTML = `
                    <div class="issue-name">${severityIcon(issue.severity)} ${issue.issue}</div>
                    <div class="issue-detail">${issue.detail}</div>
                `;
                issuesList.appendChild(item);
            });
        }

        // Metrics
        const metricsGrid = document.getElementById('metricsGrid');
        metricsGrid.innerHTML = '';
        if (data.features) {
            data.features.forEach((feat, i) => {
                const item = document.createElement('div');
                item.className = 'metric-item';
                item.style.animationDelay = `${i * 0.05}s`;
                item.innerHTML = `
                    <div class="metric-value">${feat.value}</div>
                    <div class="metric-name">${feat.name}</div>
                `;
                metricsGrid.appendChild(item);
            });
        }

        // Tips
        const tipsList = document.getElementById('tipsList');
        tipsList.innerHTML = '';
        if (data.tips) {
            data.tips.forEach((tip, i) => {
                const li = document.createElement('li');
                li.style.animationDelay = `${i * 0.1}s`;
                li.textContent = tip;
                tipsList.appendChild(li);
            });
        }

        // Annotated image
        if (data.annotated_image) {
            annotatedSection.classList.remove('hidden');
            document.getElementById('originalImg').src = previewImage.src;
            document.getElementById('annotatedImg').src = 'data:image/jpeg;base64,' + data.annotated_image;
        }

        // Scroll to results
        document.getElementById('resultsPanel').scrollIntoView({ behavior: 'smooth', block: 'start' });
    }

    // ─── Helpers ───
    function formatLabel(label) {
        return label.replace(/_/g, ' ').replace(/\b\w/g, c => c.toUpperCase());
    }

    function severityIcon(severity) {
        const icons = {
            good: '✅',
            high: '🔴',
            medium: '🟠',
            low: '🔵'
        };
        return icons[severity] || '⚪';
    }

    function showToast(message) {
        toastMessage.textContent = message;
        errorToast.classList.remove('hidden');
        errorToast.classList.add('show');
        setTimeout(() => {
            errorToast.classList.remove('show');
            setTimeout(() => errorToast.classList.add('hidden'), 300);
        }, 4000);
    }

    // ─── Smooth scroll for nav links ───
    document.querySelectorAll('.nav-link').forEach(link => {
        link.addEventListener('click', (e) => {
            const href = link.getAttribute('href');
            if (href && href.startsWith('#')) {
                e.preventDefault();
                const target = document.querySelector(href);
                if (target) {
                    target.scrollIntoView({ behavior: 'smooth' });
                }
                // Update active state
                document.querySelectorAll('.nav-link').forEach(l => l.classList.remove('active'));
                link.classList.add('active');
            }
        });
    });
});
