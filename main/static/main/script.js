// Typing animation
var typed = new Typed("#typing", {
    strings: ["AI/ML Engineer", "Django Developer", "Problem Solver"],
    typeSpeed: 50,
    backSpeed: 30,
    loop: true
});

// Particles background
particlesJS("particles-js", {
    particles: {
        number: { value: 80 },
        size: { value: 3 },
        move: { speed: 2 },
        line_linked: { enable: true }
    }
});