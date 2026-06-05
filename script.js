document.addEventListener('DOMContentLoaded', () => {
    // Initialize Swiper (Exact same library Elementor uses)
    const swiper = new Swiper('.mySwiper', {
        effect: 'slide',
        loop: true,
        autoplay: {
            delay: 5000,
            disableOnInteraction: false,
        },
        navigation: {
            nextEl: '.swiper-button-next',
            prevEl: '.swiper-button-prev',
        },
        pagination: {
            el: '.swiper-pagination',
            clickable: true,
        },
        grabCursor: true,
    });

    // --- Buy Button Logic ---
    const buyBtn = document.querySelector('.buy-btn');
    if (buyBtn) {
        buyBtn.addEventListener('click', () => {
            alert("Redirecting to secure checkout...");
            // window.location.href = "https://store.blizmatt.com/checkout/";
        });
    }

    // Trigger animations when scrolled into view (Intersection Observer)
    const observerOptions = {
        threshold: 0.1,
        rootMargin: "0px 0px -50px 0px"
    };

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                // Remove the initial zero opacity inline style if any, though CSS handles it
                entry.target.style.animationPlayState = 'running';
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);

    // If we wanted scroll-based animations on elements further down
    const animatedElements = document.querySelectorAll('.sales-content');
    animatedElements.forEach(el => observer.observe(el));
});
