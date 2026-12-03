
// CASEZERO homepage interactions

// Reveal elements while scrolling
const revealObserver = new IntersectionObserver((entries, observer) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add("visible");
            observer.unobserve(entry.target);
        }
    });
}, { threshold: 0.12 });

document.querySelectorAll(".reveal").forEach(el => {
    revealObserver.observe(el);
});

// Typewriter headline
const typingElement = document.querySelector("#typing-text");

if (typingElement) {
    const phrase = "HIDDEN IN THE DETAILS.";
    let index = 0;

    const type = () => {
        if (index < phrase.length) {
            typingElement.textContent += phrase.charAt(index++);
            window.setTimeout(type, 72);
        }
    };

    type();
}

// Atmospheric floating dust
const particleContainer = document.querySelector(".particles");

if (
    particleContainer &&
    !window.matchMedia("(prefers-reduced-motion: reduce)").matches
) {
    for (let i = 0; i < 34; i++) {
        const particle = document.createElement("span");

        particle.className = "particle";
        particle.style.left = `${Math.random() * 100}%`;
        particle.style.animationDelay = `${Math.random() * 9}s`;
        particle.style.animationDuration = `${6 + Math.random() * 9}s`;
        particle.style.opacity = `${0.25 + Math.random() * 0.6}`;

        particleContainer.appendChild(particle);
    }
}

// Cursor-following spotlight
const hero = document.querySelector(".hero");

if (
    hero &&
    window.matchMedia("(hover: hover) and (pointer: fine)").matches
) {
    hero.addEventListener("pointermove", event => {
        const rect = hero.getBoundingClientRect();

        hero.style.setProperty("--mx", `${event.clientX - rect.left}px`);
        hero.style.setProperty("--my", `${event.clientY - rect.top}px`);
    });
}

// Interactive evidence items
const inspectorTitle = document.querySelector("#inspector-title");
const inspectorNote = document.querySelector("#inspector-note");

const modal = document.querySelector("#evidence-modal");
const modalTitle = document.querySelector("#modal-title");
const modalNote = document.querySelector("#modal-note");

document.querySelectorAll(".evidence-trigger").forEach(pin => {

    pin.addEventListener("click", () => {

        const title = pin.dataset.title || "EVIDENCE";
        const note = pin.dataset.note || "No additional field note available.";

        if (inspectorTitle) {
            inspectorTitle.textContent = title;
        }

        if (inspectorNote) {
            inspectorNote.textContent = note;
        }

        if (modalTitle) {
            modalTitle.textContent = title;
        }

        if (modalNote) {
            modalNote.textContent = note;
        }

        if (modal) {
            modal.classList.add("open");
            modal.setAttribute("aria-hidden", "false");
            modal.querySelector(".modal-close")?.focus();
        }
    });
});

// Close evidence popup
const closeModal = () => {
    if (!modal) return;

    modal.classList.remove("open");
    modal.setAttribute("aria-hidden", "true");
};

modal?.querySelector(".modal-close")?.addEventListener("click", closeModal);

modal?.querySelector(".modal-backdrop")?.addEventListener("click", closeModal);

document.addEventListener("keydown", event => {
    if (event.key === "Escape") {
        closeModal();
    }
});

// 3D tilt for case cards
if (window.matchMedia("(hover: hover) and (pointer: fine)").matches) {

    document.querySelectorAll(".case-card").forEach(card => {

        card.addEventListener("pointermove", event => {

            const rect = card.getBoundingClientRect();

            const x = (event.clientX - rect.left) / rect.width - 0.5;
            const y = (event.clientY - rect.top) / rect.height - 0.5;

            card.style.transform =
                `perspective(900px) rotateY(${x * 7}deg) rotateX(${-y * 7}deg) translateY(-5px)`;
        });

        card.addEventListener("pointerleave", () => {
            card.style.transform = "";
        });
    });
}

// Mobile navigation
const menuButton = document.querySelector(".menu-toggle");
const navLinks = document.querySelector(".nav-links");

menuButton?.addEventListener("click", () => {

    const open = navLinks.classList.toggle("open");

    menuButton.setAttribute("aria-expanded", String(open));
});

navLinks?.querySelectorAll("a").forEach(link => {

    link.addEventListener("click", () => {

        navLinks.classList.remove("open");

        menuButton?.setAttribute("aria-expanded", "false");
    });
});

// Back-to-top control
const topButton = document.querySelector(".back-to-top");

window.addEventListener("scroll", () => {

    topButton?.classList.toggle("show", window.scrollY > 500);

}, { passive: true });

topButton?.addEventListener("click", () => {

    window.scrollTo({
        top: 0,
        behavior: "smooth"
    });

});
