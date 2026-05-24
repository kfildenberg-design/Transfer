document.addEventListener("DOMContentLoaded", function() {
    
    // Navbar scroll effect with enhanced styling
    const navbar = document.getElementById("navbar");
    window.addEventListener("scroll", function() {
        if (window.scrollY > 80) {
            navbar.classList.add("scrolled");
        } else {
            navbar.classList.remove("scrolled");
        }
    });
    
    // Mobile menu toggle
    const mobileMenuToggle = document.getElementById("mobileMenuToggle");
    const mobileMenu = document.getElementById("mobileMenu");
    const mobileMenuClose = document.getElementById("mobileMenuClose");
    
    if (mobileMenuToggle && mobileMenu && mobileMenuClose) {
        mobileMenuToggle.setAttribute("aria-expanded", "false");
        mobileMenuToggle.addEventListener("click", function() {
            mobileMenu.classList.add("active");
            document.body.style.overflow = "hidden";
            mobileMenuToggle.style.opacity = "0.5";
            mobileMenuToggle.setAttribute("aria-expanded", "true");
        });
        
        mobileMenuClose.addEventListener("click", function() {
            mobileMenu.classList.remove("active");
            document.body.style.overflow = "";
            mobileMenuToggle.style.opacity = "1";
            mobileMenuToggle.setAttribute("aria-expanded", "false");
        });
        
        document.querySelectorAll(".mobile-nav-link").forEach(function(link) {
            link.addEventListener("click", function() {
                mobileMenu.classList.remove("active");
                document.body.style.overflow = "";
                mobileMenuToggle.style.opacity = "1";
                mobileMenuToggle.setAttribute("aria-expanded", "false");
            });
        });
        
        mobileMenu.addEventListener("click", function(e) {
            if (e.target === this) {
                this.classList.remove("active");
                document.body.style.overflow = "";
                mobileMenuToggle.style.opacity = "1";
                mobileMenuToggle.setAttribute("aria-expanded", "false");
            }
        });

        document.addEventListener("keydown", function(e) {
            if (e.key === "Escape" && mobileMenu.classList.contains("active")) {
                mobileMenu.classList.remove("active");
                document.body.style.overflow = "";
                mobileMenuToggle.style.opacity = "1";
                mobileMenuToggle.setAttribute("aria-expanded", "false");
            }
        });
    }
    
    // Smooth scroll for anchor links with navbar offset
    document.querySelectorAll("a[href^='#']").forEach(function(anchor) {
        anchor.addEventListener("click", function(e) {
            const href = this.getAttribute("href");
            if (href === "#" || href.length <= 1) return;
            
            e.preventDefault();
            const target = document.querySelector(href);
            if (target) {
                const topBarHeight = 40;
                const navbarHeight = 80;
                const offset = topBarHeight + navbarHeight + 20;
                const top = target.offsetTop - offset;
                window.scrollTo({ top: Math.max(0, top), behavior: "smooth" });
            }
        });
    });
    
    // FAQ Accordion - smooth expansion
    document.querySelectorAll(".faq-question").forEach(function(button) {
        button.addEventListener("click", function() {
            const item = this.closest(".faq-item");
            const isActive = item.classList.contains("active");
            
            document.querySelectorAll(".faq-item").forEach(function(faq) {
                faq.classList.remove("active");
            });
            
            if (!isActive) {
                item.classList.add("active");
            }
        });
    });
    
    // Booking form support logic
    const bookingForm = document.getElementById("bookingForm");
    if (bookingForm) {
        // Remove error styling on input
        bookingForm.querySelectorAll("input, select").forEach(function(field) {
            field.addEventListener("input", function() {
                this.classList.remove("error");
                this.parentElement.classList.remove("has-error");
            });
            
            field.addEventListener("change", function() {
                this.classList.remove("error");
                this.parentElement.classList.remove("has-error");
            });
        });
    }
    
    // Modal close
    window.closeModal = function() {
        const modal = document.getElementById("successModal");
        if (modal) {
            modal.classList.remove("active");
        }
    };
    
    // Close modal on background click
    document.addEventListener("click", function(e) {
        if (e.target.classList.contains("modal")) {
            e.target.classList.remove("active");
        }
    });
    
    // Scroll animations using Intersection Observer with stagger effect
    const animateElements = document.querySelectorAll("[data-animate]");

    if (animateElements.length) {
        if ("IntersectionObserver" in window) {
            const observer = new IntersectionObserver(function(entries) {
                entries.forEach(function(entry) {
                    if (entry.isIntersecting) {
                        const delay = parseInt(entry.target.dataset.delay) || 0;
                        setTimeout(function() {
                            entry.target.classList.add("animated");
                        }, delay);
                        observer.unobserve(entry.target);
                    }
                });
            }, { 
                threshold: 0.08,
                rootMargin: "0px 0px -80px 0px"
            });

            animateElements.forEach(function(el, index) {
                el.setAttribute("data-delay", index * 50);
                observer.observe(el);
            });
        } else {
            animateElements.forEach(function(el) {
                el.classList.add("animated");
            });
        }
    }
    
    // Add stagger animation for grid items (CSS fallback)
    document.querySelectorAll(
        ".services-grid .service-card, " +
        ".features-grid .feature-card, " +
        ".routes-grid .route-card, " +
        ".contact-grid .contact-card"
    ).forEach(function(el, index) {
        el.style.animationDelay = (index * 0.08) + "s";
    });
    
    // Parallax effect for hero section
    const hero = document.querySelector(".hero");
    if (hero) {
        window.addEventListener("scroll", function() {
            const scrollY = window.scrollY;
            const activeSlide = hero.querySelector('.hero-slide.active');
            if (activeSlide) {
                // Subtle parallax effect on the active hero slide
                activeSlide.style.backgroundPosition = `center ${scrollY * 0.5}px`;
            }
        });
    }
    
    // Add slide in animation styles dynamically
    const style = document.createElement("style");
    style.textContent = `
        @keyframes slideInUp {
            from { 
                opacity: 0; 
                transform: translateY(30px); 
            }
            to { 
                opacity: 1; 
                transform: translateY(0); 
            }
        }
    `;
    document.head.appendChild(style);
    
    // Set minimum date to today for date input
    const dateInput = document.getElementById("date");
    if (dateInput) {
        const today = new Date().toISOString().split("T")[0];
        dateInput.setAttribute("min", today);
    }

    // Theme switcher
    const themeToggleButtons = document.querySelectorAll("[data-theme-toggle]");
    const rootElement = document.body;

    function updateThemeButtons(theme) {
        themeToggleButtons.forEach(function(button) {
            const icon = button.querySelector(".theme-toggle-icon i");
            const label = button.querySelector(".theme-toggle-text");
            if (icon) {
                icon.classList.toggle("fa-sun", theme === "light");
                icon.classList.toggle("fa-moon", theme === "dark");
            }
            if (label) {
                label.textContent = theme === "light" ? (window.navigator.language.startsWith("ru") ? "Светлая" : "Light") : (window.navigator.language.startsWith("ru") ? "Тёмная" : "Dark");
            }
        });
    }

    function applyTheme(theme) {
        rootElement.classList.toggle("light-theme", theme === "light");
        localStorage.setItem("siteTheme", theme);
        updateThemeButtons(theme);
    }

    const savedTheme = localStorage.getItem("siteTheme");
    const defaultTheme = savedTheme || ((window.matchMedia && window.matchMedia("(prefers-color-scheme: light)").matches) ? "light" : "dark");
    applyTheme(defaultTheme);

    themeToggleButtons.forEach(function(button) {
        button.addEventListener("click", function() {
            const currentTheme = rootElement.classList.contains("light-theme") ? "light" : "dark";
            applyTheme(currentTheme === "light" ? "dark" : "light");
        });
    });
    
    // Add focus effect to form elements
    document.querySelectorAll(".form-group input, .form-group select").forEach(function(field) {
        field.addEventListener("focus", function() {
            this.parentElement.style.opacity = "1";
        });
        
        field.addEventListener("blur", function() {
            if (!this.value) {
                this.parentElement.style.opacity = "0.8";
            }
        });
    });
});
