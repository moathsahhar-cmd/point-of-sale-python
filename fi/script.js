// script.js
const toggleBtn = document.getElementById("toggleMode");
const body = document.body;

function applyMode(mode) {
  if (mode === "dark") {
    body.classList.add("dark-mode");
  } else {
    body.classList.remove("dark-mode");
  }
}

const savedMode = localStorage.getItem("mode") || "light";
applyMode(savedMode);

toggleBtn.addEventListener("click", () => {
  const currentMode = body.classList.contains("dark-mode") ? "dark" : "light";
  const newMode = currentMode === "dark" ? "light" : "dark";
  applyMode(newMode);
  localStorage.setItem("mode", newMode);
});

const scrollBtn = document.getElementById("scrollTopBtn");

window.onscroll = () => {
  if (window.scrollY > 300) {
    scrollBtn.style.display = "block";
  } else {
    scrollBtn.style.display = "none";
  }
};

scrollBtn.addEventListener("click", () => {
  window.scrollTo({ top: 0, behavior: "smooth" });
});

const menu = document.getElementById("menu");
const toggleMenu = document.getElementById("toggleMenu");

toggleMenu.addEventListener("click", () => {
  menu.classList.toggle("active");
});

const navLinks = document.querySelectorAll("nav a");
const sections = document.querySelectorAll("section");

window.addEventListener("scroll", () => {
  let current = "";
  sections.forEach(section => {
    const sectionTop = section.offsetTop;
    if (scrollY >= sectionTop - 60) {
      current = section.getAttribute("id");
    }
  });

  navLinks.forEach(link => {
    link.classList.remove("active");
    if (link.getAttribute("href") === `#${current}`) {
      link.classList.add("active");
    }
  });
});
