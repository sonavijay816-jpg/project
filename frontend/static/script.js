// Wait for the DOM to load
document.addEventListener("DOMContentLoaded", () => {
    // Smooth scroll for internal navigation links
    const navLinks = document.querySelectorAll("nav ul li a");

    navLinks.forEach(link => {
        link.addEventListener("click", function (event) {
            const href = this.getAttribute("href");
            if (href.startsWith("#")) {
                event.preventDefault();
                const targetId = href.substring(1);
                const target = document.getElementById(targetId);
                if (target) {
                    target.scrollIntoView({ behavior: "smooth" });
                }
            }
        });
    });

    // Hero section fade-in effect
    const heroContent = document.querySelector(".hero-content");
    if (heroContent) {
        heroContent.style.opacity = 0;
        heroContent.style.transition = "opacity 1.5s";
        setTimeout(() => {
            heroContent.style.opacity = 1;
        }, 200);
    }

});