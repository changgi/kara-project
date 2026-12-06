/* KARA Project · Site JS */

(function() {
    'use strict';
    
    // Mobile menu toggle
    const navToggle = document.querySelector('.nav-toggle');
    const navLinks = document.querySelector('.nav-links');
    
    if (navToggle && navLinks) {
        navToggle.addEventListener('click', () => {
            navLinks.classList.toggle('open');
            navToggle.setAttribute('aria-expanded', 
                navLinks.classList.contains('open') ? 'true' : 'false');
        });
    }
    
    // Active nav highlighting based on current path
    const currentPath = window.location.pathname;
    document.querySelectorAll('.nav-links a').forEach(link => {
        const href = link.getAttribute('href');
        if (href === '/' && (currentPath === '/' || currentPath === '/index.html')) {
            link.classList.add('active');
        } else if (href !== '/' && currentPath.startsWith(href)) {
            link.classList.add('active');
        }
    });
    
    // Smooth fade-up on scroll for elements with [data-fade]
    const fadeElements = document.querySelectorAll('[data-fade]');
    if (fadeElements.length && 'IntersectionObserver' in window) {
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('fade-up');
                    observer.unobserve(entry.target);
                }
            });
        }, { threshold: 0.1 });
        
        fadeElements.forEach(el => observer.observe(el));
    }
    
    // Animated number counter
    const counters = document.querySelectorAll('[data-count]');
    if (counters.length && 'IntersectionObserver' in window) {
        const counterObserver = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    animateCounter(entry.target);
                    counterObserver.unobserve(entry.target);
                }
            });
        }, { threshold: 0.5 });
        
        counters.forEach(c => counterObserver.observe(c));
    }
    
    function animateCounter(el) {
        const target = parseInt(el.getAttribute('data-count'), 10);
        const suffix = el.getAttribute('data-suffix') || '';
        const duration = 1800;
        const start = performance.now();
        
        function tick(now) {
            const elapsed = now - start;
            const progress = Math.min(elapsed / duration, 1);
            const eased = 1 - Math.pow(1 - progress, 3); // easeOutCubic
            const value = Math.floor(target * eased);
            el.textContent = formatNumber(value) + suffix;
            
            if (progress < 1) {
                requestAnimationFrame(tick);
            } else {
                el.textContent = formatNumber(target) + suffix;
            }
        }
        
        requestAnimationFrame(tick);
    }
    
    function formatNumber(n) {
        return n.toLocaleString('en-US');
    }
    
    // Console branding
    console.log('%c K·A·R·A Project ', 
        'background: #8b1a1a; color: #faf7f2; font-size: 16px; padding: 8px 16px; font-family: serif; font-weight: bold;');
    console.log('%c Soli Deo Gloria ', 
        'color: #b8860b; font-style: italic; font-size: 12px;');
    console.log('%c GitHub: https://github.com/kara-project ', 
        'color: #4a3f33; font-size: 11px;');
})();
