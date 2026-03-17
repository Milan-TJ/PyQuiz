// Toggle answer review section
const toggleBtn = document.getElementById('toggleAnswers');
const answersReview = document.getElementById('answersReview');

if (toggleBtn && answersReview) {
    toggleBtn.addEventListener('click', () => {
        const isHidden = answersReview.style.display === 'none';
        answersReview.style.display = isHidden ? 'block' : 'none';
        toggleBtn.innerHTML = isHidden
            ? `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
                <path d="M17.94 17.94A10.07 10.07 0 0 1 12 20c-7 0-11-8-11-8a18.45 18.45 0 0 1 5.06-5.94M9.9 4.24A9.12 9.12 0 0 1 12 4c7 0 11 8 11 8a18.5 18.5 0 0 1-2.16 3.19m-6.72-1.07a3 3 0 1 1-4.24-4.24"/>
                <line x1="1" y1="1" x2="23" y2="23"/>
               </svg> Hide Answers`
            : `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
                <path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"/>
                <circle cx="12" cy="12" r="3"/>
               </svg> Show Answers`;
    });
}

// Keyboard shortcut: A-D keys to select options
document.addEventListener('keydown', (e) => {
    const keys = { 'a': 0, 'b': 1, 'c': 2, 'd': 3 };
    const idx = keys[e.key.toLowerCase()];
    if (idx !== undefined) {
        const radios = document.querySelectorAll('input[type="radio"]');
        if (radios[idx]) {
            radios[idx].checked = true;
            radios[idx].dispatchEvent(new Event('change', { bubbles: true }));
        }
    }
    if (e.key === 'Enter') {
        const form = document.getElementById('quizForm');
        if (form) form.submit();
    }
});

// Animate score ring on load
document.addEventListener('DOMContentLoaded', () => {
    const ring = document.querySelector('.ring-fill');
    if (ring) {
        const target = ring.style.strokeDasharray;
        ring.style.strokeDasharray = '0 314';
        setTimeout(() => { ring.style.strokeDasharray = target; }, 100);
    }
});
