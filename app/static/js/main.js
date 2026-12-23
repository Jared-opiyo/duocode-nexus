document.documentElement.classList.add("js-enabled");

document.addEventListener("DOMContentLoaded", () => {
    const menuToggle = document.getElementById("menuToggle");
    const primaryNavigation = document.getElementById("primaryNavigation");
    const siteHeader = document.querySelector(".site-header");

    // Mobile navigation
    if (menuToggle && primaryNavigation) {
        const closeMenu = () => {
            menuToggle.classList.remove("is-active");
            primaryNavigation.classList.remove("is-open");
            menuToggle.setAttribute("aria-expanded", "false");
            document.body.classList.remove("nav-open");
        };

        const openMenu = () => {
            menuToggle.classList.add("is-active");
            primaryNavigation.classList.add("is-open");
            menuToggle.setAttribute("aria-expanded", "true");
            document.body.classList.add("nav-open");
        };

        menuToggle.addEventListener("click", () => {
            const isOpen = primaryNavigation.classList.contains("is-open");

            if (isOpen) {
                closeMenu();
            } else {
                openMenu();
            }
        });

        primaryNavigation.querySelectorAll("a").forEach(link => {
            link.addEventListener("click", closeMenu);
        });

        document.addEventListener("keydown", event => {
            if (event.key === "Escape") {
                closeMenu();
            }
        });

        window.addEventListener("resize", () => {
            if (window.innerWidth > 900) {
                closeMenu();
            }
        });
    }

    // Header scroll effect
    const updateHeader = () => {
        if (siteHeader) {
            siteHeader.classList.toggle("is-scrolled", window.scrollY > 30);
        }
    };

    updateHeader();
    window.addEventListener("scroll", updateHeader, { passive: true });

    // Scroll reveal animations
    const revealElements = document.querySelectorAll(".reveal");

    if ("IntersectionObserver" in window &&
        !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {

        const observer = new IntersectionObserver((entries, observer) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add("is-visible");
                    observer.unobserve(entry.target);
                }
            });
        }, {
            threshold: 0.12
        });

        revealElements.forEach(element => observer.observe(element));

    } else {
        revealElements.forEach(element => {
            element.classList.add("is-visible");
        });
    }
    // Animated company statistics counters
    const counterElements = document.querySelectorAll("[data-counter]");

    const animateCounter = (element) => {
        if (element.dataset.animated === "true") return;

        element.dataset.animated = "true";

        const target = Number(element.dataset.counter);
        const suffix = element.dataset.suffix || "";
        const padding = Number(element.dataset.pad || 0);
        const duration = 1800;
        const startTime = performance.now();

        const updateCounter = (currentTime) => {
            const progress = Math.min((currentTime - startTime) / duration, 1);
            const easedProgress = 1 - Math.pow(1 - progress, 4);
            const currentValue = Math.round(target * easedProgress);

            element.textContent =
                String(currentValue).padStart(padding, "0") + suffix;

            if (progress < 1) {
                requestAnimationFrame(updateCounter);
            } else {
                element.textContent =
                    String(target).padStart(padding, "0") + suffix;
            }
        };

        requestAnimationFrame(updateCounter);
    };

    if (counterElements.length) {
        if (
            "IntersectionObserver" in window &&
            !window.matchMedia("(prefers-reduced-motion: reduce)").matches
        ) {
            const counterObserver = new IntersectionObserver((entries, observer) => {
                entries.forEach(entry => {
                    if (entry.isIntersecting) {
                        animateCounter(entry.target);
                        observer.unobserve(entry.target);
                    }
                });
            }, {
                threshold: 0.4
            });

            counterElements.forEach(element => {
                counterObserver.observe(element);
            });
        } else {
            counterElements.forEach(element => {
                const target = Number(element.dataset.counter);
                const suffix = element.dataset.suffix || "";
                const padding = Number(element.dataset.pad || 0);

                element.textContent =
                    String(target).padStart(padding, "0") + suffix;
            });
        }
    }

});
