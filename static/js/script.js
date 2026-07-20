// JavaScript for Online Feedback Collector
document.addEventListener('DOMContentLoaded', () => {
    
    // 1. Interactive Star Rating Selector
    const starInputs = document.querySelectorAll('.star-rating input');
    const ratingLabel = document.getElementById('ratingSelectedLabel');
    
    const ratingLabels = {
        '1': '1 Star - Needs Improvement 😞',
        '2': '2 Stars - Fair 😐',
        '3': '3 Stars - Average 🙂',
        '4': '4 Stars - Good 😀',
        '5': '5 Stars - Excellent! 🌟'
    };

    if (starInputs.length > 0 && ratingLabel) {
        starInputs.forEach(input => {
            input.addEventListener('change', (e) => {
                const val = e.target.value;
                ratingLabel.textContent = ratingLabels[val] || `${val} Stars`;
                ratingLabel.style.color = '#4f46e5';
            });
        });
    }

    // 2. Feedback Form AJAX Submission & Validation
    const feedbackForm = document.getElementById('feedbackForm');
    const formAlertContainer = document.getElementById('formAlertContainer');

    if (feedbackForm) {
        feedbackForm.addEventListener('submit', async (e) => {
            e.preventDefault();

            // Client-side Validation
            const nameInput = document.getElementById('name');
            const emailInput = document.getElementById('email');
            const ratingInput = document.querySelector('input[name="rating"]:checked');
            const commentsInput = document.getElementById('comments');
            const submitBtn = document.getElementById('submitBtn');

            let errors = [];

            if (!nameInput.value.trim()) {
                errors.push('Please enter your name.');
            }

            const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
            if (!emailInput.value.trim() || !emailRegex.test(emailInput.value.trim())) {
                errors.push('Please enter a valid email address.');
            }

            if (!ratingInput) {
                errors.push('Please select a rating (1 to 5 stars).');
            }

            if (errors.length > 0) {
                showAlert(errors.join('<br>'), 'danger');
                return;
            }

            // Prepare AJAX POST Request
            const payload = {
                name: nameInput.value.trim(),
                email: emailInput.value.trim(),
                rating: parseInt(ratingInput.value),
                comments: commentsInput.value.trim()
            };

            // UI Loading state
            submitBtn.disabled = true;
            const originalBtnText = submitBtn.innerHTML;
            submitBtn.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Submitting...';

            try {
                const response = await fetch('/submit-feedback', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                        'X-Requested-With': 'XMLHttpRequest'
                    },
                    body: JSON.stringify(payload)
                });

                const data = await response.json();

                if (response.ok && data.status === 'success') {
                    showAlert(data.message, 'success');
                    feedbackForm.reset();
                    if (ratingLabel) {
                        ratingLabel.textContent = 'Tap a star to rate';
                        ratingLabel.style.color = 'var(--text-muted)';
                    }
                } else {
                    const errorMsg = data.errors ? data.errors.join('<br>') : (data.message || 'Error submitting feedback.');
                    showAlert(errorMsg, 'danger');
                }
            } catch (err) {
                console.error('Submission error:', err);
                showAlert('Network error. Please try again later.', 'danger');
            } finally {
                submitBtn.disabled = false;
                submitBtn.innerHTML = originalBtnText;
            }
        });
    }

    // Helper function to render Bootstrap alerts dynamically
    function showAlert(message, type = 'info') {
        if (!formAlertContainer) return;
        formAlertContainer.innerHTML = `
            <div class="alert alert-${type} alert-dismissible fade show alert-custom" role="alert">
                <div class="d-flex align-items-center">
                    <i class="bi ${type === 'success' ? 'bi-check-circle-fill me-2 fs-5' : 'bi-exclamation-triangle-fill me-2 fs-5'}"></i>
                    <div>${message}</div>
                </div>
                <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
            </div>
        `;
        formAlertContainer.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }

    // 3. Admin Table Quick Filter / Search
    const searchInput = document.getElementById('tableSearchInput');
    const tableBody = document.getElementById('feedbackTableBody');

    if (searchInput && tableBody) {
        searchInput.addEventListener('input', (e) => {
            const query = e.target.value.toLowerCase().trim();
            const rows = tableBody.querySelectorAll('tr');

            rows.forEach(row => {
                const text = row.textContent.toLowerCase();
                if (text.includes(query)) {
                    row.style.display = '';
                } else {
                    row.style.display = 'none';
                }
            });
        });
    }
});
