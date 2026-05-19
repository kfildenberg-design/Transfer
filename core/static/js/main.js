document.addEventListener("DOMContentLoaded", function() {
    // Navbar scroll effect
    const navbar = document.getElementById("navbar");
    window.addEventListener("scroll", function() {
        if (window.scrollY > 50) {
            navbar.classList.add("scrolled");
        } else {
            navbar.classList.remove("scrolled");
        }
    });
    
    // Mobile menu toggle
    const mobileMenuToggle = document.getElementById("mobileMenuToggle");
    const mobileMenu = document.getElementById("mobileMenu");
    const mobileMenuClose = document.getElementById("mobileMenuClose");
    
    if (mobileMenuToggle && mobileMenu) {
        mobileMenuToggle.addEventListener("click", function() {
            mobileMenu.classList.add("active");
            document.body.style.overflow = "hidden";
        });
        
        mobileMenuClose.addEventListener("click", function() {
            mobileMenu.classList.remove("active");
            document.body.style.overflow = "";
        });
        
        document.querySelectorAll(".mobile-nav-link").forEach(function(link) {
            link.addEventListener("click", function() {
                mobileMenu.classList.remove("active");
                document.body.style.overflow = "";
            });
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
                const topBarHeight = 36;
                const navbarHeight = 72;
                const offset= topBarHeight + navbarHeight + 20;
                const top = target.offsetTop - offset;
                window.scrollTo({ top: Math.max(0, top), behavior: "smooth" });
            }
        });
    });
    
    // FAQ Accordion - only one open at a time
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
    
    // Booking form with validation
    const bookingForm = document.getElementById("bookingForm");
    if (bookingForm) {
        bookingForm.addEventListener("submit", function(e) {
            e.preventDefault();
            
            // Basic validation
            const from = document.getElementById("from");
            const to = document.getElementById("to");
            const date = document.getElementById("date");
            const time = document.getElementById("time");
            
            let isValid = true;
            
            [from, to, date, time].forEach(function(field) {
                if (field && !field.value.trim()) {
                    field.style.borderColor = "#C62828";
                    isValid = false;
                } else if (field) {
                    field.style.borderColor = "";
                }
            });
            
            if (isValid) {
                const modal = document.getElementById("successModal");
                if (modal) {
                    modal.classList.add("active");
                }
                this.reset();
            }
        });
        
        // Remove error styling on input
        bookingForm.querySelectorAll("input, select").forEach(function(field) {
            field.addEventListener("input", function() {
                this.style.borderColor = "";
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
    
    // Scroll animations using Intersection Observer
    const animateElements = document.querySelectorAll("[data-animate]");
    const observer = new IntersectionObserver(function(entries) {
        entries.forEach(function(entry) {
            if (entry.isIntersecting) {
                entry.target.classList.add("animated");
                observer.unobserve(entry.target);
            }
        });
    }, { 
        threshold: 0.1,
        rootMargin: "0px 0px -50px 0px"
    });
    
    animateElements.forEach(function(el, index) {
        el.style.animationDelay = (index * 0.1) + "s";
        observer.observe(el);
    });
    
    // Add stagger animation for grid items
    document.querySelectorAll(".services-grid .service-card, .features-grid .feature-card").forEach(function(el, index) {
        el.style.transitionDelay = (index * 0.1) + "s";
    });
});