document.addEventListener('DOMContentLoaded', function() {
    // Flash messages
    const flashMessages = document.getElementById('flash-messages');
    if (flashMessages) {
        setTimeout(() => {
            flashMessages.style.opacity = '0';
            flashMessages.style.transform = 'translateY(-20px)';
            setTimeout(() => flashMessages.remove(), 500);
        }, 5000);

        flashMessages.addEventListener('click', () => {
            flashMessages.style.opacity = '0';
            flashMessages.style.transform = 'translateY(-20px)';
            setTimeout(() => flashMessages.remove(), 500);
        });
    }

    // Smooth scrolling
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            document.querySelector(this.getAttribute('href')).scrollIntoView({
                behavior: 'smooth'
            });
        });
    });

    // Mobile menu toggle
    const navToggle = document.querySelector('.nav-toggle');
    const navLinks = document.querySelector('.nav-links'); // menu container
    const navLinkItems = navLinks.querySelectorAll('a');

    navToggle.addEventListener('click', () => {
        navLinks.classList.toggle('show');
        navToggle.classList.toggle('active');
    });

    // Close menu when clicking a link
    navLinkItems.forEach(link => {
        link.addEventListener('click', () => {
            navLinks.classList.remove('show');
            navToggle.classList.remove('active');
        });
    });
});
