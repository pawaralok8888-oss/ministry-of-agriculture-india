document.addEventListener('DOMContentLoaded', () => {
    // Mobile Navigation Toggle
    const hamburger = document.querySelector('.hamburger');
    const navLinks = document.querySelector('.nav-links');

    if (hamburger) {
        hamburger.addEventListener('click', () => {
            navLinks.classList.toggle('active');
            
            // Toggle hamburger icon between bars and times (close)
            const icon = hamburger.querySelector('i');
            if (navLinks.classList.contains('active')) {
                icon.classList.remove('fa-bars');
                icon.classList.add('fa-times');
            } else {
                icon.classList.remove('fa-times');
                icon.classList.add('fa-bars');
            }
        });
    }

    // Animated Counters for Statistics
    const counters = document.querySelectorAll('.counter');
    const speed = 200; // The lower the slower

    const animateCounters = () => {
        counters.forEach(counter => {
            const updateCount = () => {
                const target = +counter.getAttribute('data-target');
                const count = +counter.innerText;

                // Lower inc to slow and higher to fast
                const inc = target / speed;

                if (count < target) {
                    // Check if target is a float
                    if(target % 1 !== 0) {
                         counter.innerText = (count + inc).toFixed(1);
                    } else {
                         counter.innerText = Math.ceil(count + inc);
                    }
                    setTimeout(updateCount, 20);
                } else {
                    counter.innerText = target + (target % 1 !== 0 ? '' : '+');
                }
            };

            updateCount();
        });
    }

    // Intersection Observer to trigger counter animation when in view
    const statsSection = document.querySelector('.stats');
    if (statsSection) {
        const observer = new IntersectionObserver((entries) => {
            if (entries[0].isIntersecting) {
                animateCounters();
                observer.disconnect(); // Stop observing once animated
            }
        }, { threshold: 0.5 });

        observer.observe(statsSection);
    }

    // Schemes Filter Functionality
    const filterInput = document.getElementById('scheme-filter');
    if (filterInput) {
        filterInput.addEventListener('keyup', (e) => {
            const filterValue = e.target.value.toLowerCase();
            const schemeCards = document.querySelectorAll('.scheme-item');

            schemeCards.forEach(card => {
                const title = card.querySelector('h3').innerText.toLowerCase();
                const desc = card.querySelector('p').innerText.toLowerCase();

                if (title.includes(filterValue) || desc.includes(filterValue)) {
                    card.style.display = 'flex';
                } else {
                    card.style.display = 'none';
                }
            });
        });
    }
});
