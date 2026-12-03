// Reveal elements while scrolling
const revealObserver = new IntersectionObserver(
    (entries) => {
        entries.forEach((entry) => {
            if (entry.isIntersecting) {
                entry.target.classList.add("visible");
            }
        });
    },
    { threshold: 0.15 }
);

document.querySelectorAll(".reveal").forEach((element) => {
    revealObserver.observe(element);
});

// Hero typing animation
const heroText = "HIDDEN IN THE DETAILS.";
const typingElement = document.querySelector("#typing-text");

if (typingElement) {
    let index = 0;

    function typeText() {
        if (index < heroText.length) {
            typingElement.textContent += heroText[index];
            index++;
            setTimeout(typeText, 75);
        }
    }

    typeText();
}

// Floating investigation particles
const particleContainer = document.querySelector(".particles");

if (particleContainer) {
    for (let i = 0; i < 35; i++) {
        const particle = document.createElement("span");
        particle.className = "particle";

        particle.style.left = Math.random() * 100 + "%";
        particle.style.animationDelay = Math.random() * 8 + "s";
        particle.style.animationDuration =
            (5 + Math.random() * 8) + "s";

        particleContainer.appendChild(particle);
    }
}