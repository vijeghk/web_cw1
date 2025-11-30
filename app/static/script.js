// static/js/script.js
document.addEventListener('DOMContentLoaded', function() {
    // Client-side validation enhancement
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const name = form.querySelector('input[name="name"]');
            const amount = form.querySelector('input[name="amount"], input[name="target"]');

            if (name && !name.value.trim()) {
                e.preventDefault();
                name.classList.add('is-invalid');
                alert('Name is required.');
                return false;
            }

            if (amount && (isNaN(amount.value) || parseFloat(amount.value) <= 0)) {
                e.preventDefault();
                amount.classList.add('is-invalid');
                alert('Amount must be greater than 0.');
                return false;
            }
        });

        // Remove invalid class on input
        if (form.querySelector('input[name="name"]')) {
            form.querySelector('input[name="name"]').addEventListener('input', function() {
                this.classList.remove('is-invalid');
            });
        }
        if (form.querySelector('input[name="amount"], input[name="target"]')) {
            form.querySelector('input[name="amount"], input[name="target"]').addEventListener('input', function() {
                this.classList.remove('is-invalid');
            });
        }
    });

    // Keyboard navigation enhancements
    const links = document.querySelectorAll('a[href]');
    links.forEach(link => {
        link.addEventListener('keydown', function(e) {
            if (e.key === 'Enter' || e.key === ' ') {
                e.preventDefault();
                this.click();
            }
        });
    });

    // Dynamic updates for progress if AJAX were used, but static for now
    // Announce changes for screen readers
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        const liveRegion = document.createElement('div');
        liveRegion.setAttribute('aria-live', 'polite');
        liveRegion.setAttribute('aria-atomic', 'true');
        liveRegion.classList.add('sr-only');
        alert.appendChild(liveRegion);
        liveRegion.textContent = alert.textContent;
    });
});