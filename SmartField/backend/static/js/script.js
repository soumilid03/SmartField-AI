const leavesContainer = document.getElementById('leaves');
for (let i = 0; i < 20; i++) {
    const leaf = document.createElement('div');
    leaf.className = 'leaf';
    leaf.style.left = `${Math.random() * 100}%`;
    leaf.style.animationDelay = `${Math.random() * 15}s`;
    leavesContainer.appendChild(leaf);
}

// GSAP animations
gsap.registerPlugin(ScrollTrigger);

gsap.to('.hero-content', {
    opacity: 1,
    y: 0,
    duration: 1,
    delay: 0.5
});

// CTA button click redirection to /index
document.addEventListener('DOMContentLoaded', function () {
    const ctaButton = document.querySelector('.cta-button');
    if (ctaButton) {
        ctaButton.addEventListener('click', function () {
            window.location.href = '/index';
        });
    }
});
