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
