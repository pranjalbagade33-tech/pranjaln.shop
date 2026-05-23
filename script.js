// Initialize AOS
AOS.init({ duration: 1000, once: true, offset: 100, mirror: false });

// Theme Toggle
const themeToggleBtn = document.getElementById('theme-toggle');
const themeIcon = themeToggleBtn ? themeToggleBtn.querySelector('i') : null;
const body = document.body;
const currentTheme = localStorage.getItem('theme');
if (currentTheme === 'light') {
    body.classList.add('light-mode');
    if (themeIcon) { themeIcon.classList.replace('fa-moon', 'fa-sun'); }
}
if (themeToggleBtn) {
    themeToggleBtn.addEventListener('click', () => {
        body.classList.toggle('light-mode');
        if (body.classList.contains('light-mode')) {
            localStorage.setItem('theme', 'light');
            themeIcon.classList.replace('fa-moon', 'fa-sun');
        } else {
            localStorage.setItem('theme', 'dark');
            themeIcon.classList.replace('fa-sun', 'fa-moon');
        }
    });
}

// Mobile Menu Toggle
const menuBtn = document.getElementById('mobile-menu-btn');
const mobileMenu = document.getElementById('mobile-menu');
const mobileLinks = document.querySelectorAll('.mobile-link');
if (menuBtn && mobileMenu) {
    menuBtn.addEventListener('click', () => {
        const isOpen = !mobileMenu.classList.contains('-translate-y-[150%]');
        if (isOpen) {
            mobileMenu.classList.add('-translate-y-[150%]');
            menuBtn.innerHTML = '<i class="fas fa-bars"></i>';
        } else {
            mobileMenu.classList.remove('-translate-y-[150%]');
            menuBtn.innerHTML = '<i class="fas fa-times"></i>';
        }
    });
    mobileLinks.forEach(link => link.addEventListener('click', () => {
        mobileMenu.classList.add('-translate-y-[150%]');
        menuBtn.innerHTML = '<i class="fas fa-bars"></i>';
    }));
}

// Navbar scroll effect
const navbar = document.getElementById('navbar');
window.addEventListener('scroll', () => {
    navbar.classList.toggle('shadow-lg', window.scrollY > 50);
});

// Typing Effect (index.html only)
const textArray = ["Frontend Developer", "React.js", "Cloud Engineer", "AWS Enthusiast", "DevOps Learner"];
let textIndex = 0, charIndex = 0;
const typingTextSpan = document.getElementById("typing-text");
function type() {
    if (charIndex < textArray[textIndex].length) {
        typingTextSpan.textContent += textArray[textIndex].charAt(charIndex++);
        setTimeout(type, 100);
    } else { setTimeout(erase, 2000); }
}
function erase() {
    if (charIndex > 0) {
        typingTextSpan.textContent = textArray[textIndex].substring(0, --charIndex);
        setTimeout(erase, 50);
    } else {
        textIndex = (textIndex + 1) % textArray.length;
        setTimeout(type, 600);
    }
}
if (typingTextSpan) { setTimeout(type, 2250); }

// Cursor Glow
const cursorGlow = document.getElementById('cursor-glow');
if (cursorGlow) {
    document.addEventListener('mousemove', (e) => {
        cursorGlow.style.left = e.clientX + 'px';
        cursorGlow.style.top = e.clientY + 'px';
        cursorGlow.classList.replace('opacity-0', 'opacity-100');
    });
    document.addEventListener('mouseleave', () => {
        cursorGlow.classList.replace('opacity-100', 'opacity-0');
    });
}

// Scroll Progress
const scrollProgress = document.getElementById('scroll-progress');
window.addEventListener('scroll', () => {
    if (scrollProgress) {
        const totalScroll = document.documentElement.scrollTop;
        const windowHeight = document.documentElement.scrollHeight - document.documentElement.clientHeight;
        scrollProgress.style.transform = `scaleX(${totalScroll / windowHeight})`;
    }
});

// Projects Filter (projects.html only)
document.addEventListener('DOMContentLoaded', () => {
    const filterBtns = document.querySelectorAll('.proj-filter-btn');
    const projCards = document.querySelectorAll('.proj-card');
    if (!filterBtns.length) return;
    filterBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            filterBtns.forEach(b => {
                b.classList.remove('border-brand-purple', 'bg-brand-purple', 'text-white', 'shadow-[0_0_15px_rgba(139,92,246,0.4)]');
                b.classList.add('border-white/10', 'bg-dark-900', 'text-gray-400');
            });
            btn.classList.add('border-brand-purple', 'bg-brand-purple', 'text-white', 'shadow-[0_0_15px_rgba(139,92,246,0.4)]');
            btn.classList.remove('border-white/10', 'bg-dark-900', 'text-gray-400');
            const filter = btn.getAttribute('data-filter');
            projCards.forEach(card => {
                const cats = card.getAttribute('data-category').split(' ');
                if (filter === 'all' || cats.includes(filter)) {
                    card.style.display = 'flex';
                    setTimeout(() => { card.style.opacity = '1'; card.style.transform = 'scale(1)'; }, 10);
                } else {
                    card.style.opacity = '0'; card.style.transform = 'scale(0.95)';
                    setTimeout(() => { card.style.display = 'none'; }, 300);
                }
            });
        });
    });
});

// Fun Activity: random tips (used in footer widget)
(() => {
    const tips = [
        'Write a tiny util function and add tests for it.',
        'Spend 10 minutes improving a README file.',
        'Try solving one coding kata in 15 minutes.',
        'Refactor a small component to be more readable.',
        'Add a new keyboard shortcut to your editor configuration.'
    ];
    const btn = document.getElementById('fun-activity-btn');
    const out = document.getElementById('fun-activity-output');
    if (!btn || !out) return;
    btn.addEventListener('click', () => {
        const tip = tips[Math.floor(Math.random() * tips.length)];
        out.textContent = tip;
        btn.classList.add('scale-95');
        setTimeout(() => btn.classList.remove('scale-95'), 150);
    });
})();

const toastContainer = (() => {
    const container = document.createElement('div');
    container.id = 'toast-container';
    container.className = 'fixed bottom-6 right-6 z-50 flex flex-col gap-3 items-end';
    document.body.appendChild(container);
    return container;
})();

function showToast(message, type = 'success') {
    if (!toastContainer) return;
    const toast = document.createElement('div');
    const background = type === 'success' ? 'bg-emerald-500/95' : 'bg-rose-500/95';
    toast.className = `max-w-sm rounded-3xl px-5 py-4 text-sm text-white shadow-2xl shadow-black/30 ${background} border border-white/10 opacity-0 transform transition-all duration-300`;
    toast.textContent = message;
    toastContainer.appendChild(toast);
    requestAnimationFrame(() => {
        toast.classList.remove('opacity-0');
        toast.classList.add('translate-y-0');
    });
    setTimeout(() => {
        toast.classList.add('opacity-0');
        setTimeout(() => toast.remove(), 400);
    }, 4000);
}

// Static contact form handler (posts to Django API)
(() => {
    const form = document.getElementById('static-contact-form');
    if (!form) return;
    const statusEl = document.getElementById('static-contact-status');
    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        const name = document.getElementById('contact-name').value.trim();
        const email = document.getElementById('contact-email').value.trim();
        const message = document.getElementById('contact-message').value.trim();
        if (!name || !email || !message) {
            showToast('Please fill in all fields.', 'error');
            if (statusEl) {
                statusEl.textContent = 'Please fill all fields.';
                statusEl.classList.remove('hidden');
            }
            return;
        }
        if (statusEl) {
            statusEl.textContent = 'Sending...';
            statusEl.classList.remove('hidden');
        }
        try {
            const origin = window.location.origin && window.location.origin !== 'null' ? window.location.origin : null;
            const apiBase = window.API_BASE || origin || 'http://127.0.0.1:8000';
            const res = await fetch(new URL('/api/contact/', apiBase).toString(), {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ name, email, message })
            });
            const data = await res.json();
            if (!res.ok) throw new Error(data.detail || 'Network error');
            showToast(data.message || 'Message sent successfully!', 'success');
            form.reset();
            if (statusEl) {
                statusEl.textContent = data.message || 'Message sent successfully.';
                statusEl.classList.remove('hidden');
            }
        } catch (err) {
            showToast('Unable to send message. Try again later.', 'error');
            if (statusEl) {
                statusEl.textContent = 'Unable to send message. Try again later.';
                statusEl.classList.remove('hidden');
            }
        }
    });
})();
