/* ─────────────────────────────────────────────
   app.js — Customer Purchase Survey Analytics
   ───────────────────────────────────────────── */

// ── Google Form URL (provided by user)
const SURVEY_URL =
  "https://docs.google.com/forms/d/e/1FAIpQLSc-cTcq0PpbDJlSaT_MWhrh598eKOp_r0fKrromBfIrwkmr-Q/viewform?usp=publish-editor";

/* ── Navbar scroll effect ── */
window.addEventListener("scroll", () => {
  const navbar = document.getElementById("navbar");
  if (window.scrollY > 40) {
    navbar.classList.add("scrolled");
  } else {
    navbar.classList.remove("scrolled");
  }
});

/* ── Counter animation for hero stats ── */
function animateCounter(el, target, duration = 1600) {
  const start = performance.now();
  const startVal = 0;

  function step(timestamp) {
    const elapsed = timestamp - start;
    const progress = Math.min(elapsed / duration, 1);
    // ease-out cubic
    const eased = 1 - Math.pow(1 - progress, 3);
    const current = Math.floor(startVal + (target - startVal) * eased);
    el.textContent = current;
    if (progress < 1) requestAnimationFrame(step);
  }
  requestAnimationFrame(step);
}

// Observe hero stats and trigger counters when visible
const statNumbers = document.querySelectorAll(".stat-number");
const statsObserver = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        const el = entry.target;
        const target = parseInt(el.dataset.target, 10);
        animateCounter(el, target);
        statsObserver.unobserve(el);
      }
    });
  },
  { threshold: 0.5 }
);
statNumbers.forEach((el) => statsObserver.observe(el));

/* ── Chart bars animate on scroll ── */
const chartBars = document.querySelectorAll(".chart-bar");
const barObserver = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.style.animation = "barGrow 1s ease-out both";
        barObserver.unobserve(entry.target);
      }
    });
  },
  { threshold: 0.3 }
);
chartBars.forEach((bar) => barObserver.observe(bar));

/* ── Open Survey function ── */
function openSurvey() {
  // Show loading overlay
  const overlay = document.getElementById("loading-overlay");
  overlay.classList.add("active");

  // Add loading state to buttons
  document.querySelectorAll(".btn-primary").forEach((btn) => {
    btn.classList.add("loading");
  });

  // Short delay then open form in new tab
  setTimeout(() => {
    window.open(SURVEY_URL, "_blank", "noopener,noreferrer");
    overlay.classList.remove("active");
    document.querySelectorAll(".btn-primary").forEach((btn) => {
      btn.classList.remove("loading");
    });
  }, 900);
}

/* ── Keyboard accessibility — dismiss overlay on Escape ── */
document.addEventListener("keydown", (e) => {
  if (e.key === "Escape") {
    document.getElementById("loading-overlay").classList.remove("active");
    document.querySelectorAll(".btn-primary").forEach((btn) => {
      btn.classList.remove("loading");
    });
  }
});

/* ── Smooth reveal animation for cards ── */
const revealCards = document.querySelectorAll(
  ".flow-step, .insight-card, .kpi-card"
);
const revealObserver = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry, i) => {
      if (entry.isIntersecting) {
        setTimeout(() => {
          entry.target.style.opacity = "1";
          entry.target.style.transform = "translateY(0)";
        }, i * 80);
        revealObserver.unobserve(entry.target);
      }
    });
  },
  { threshold: 0.1 }
);

revealCards.forEach((card) => {
  card.style.opacity = "0";
  card.style.transform = "translateY(24px)";
  card.style.transition = "opacity 0.5s ease, transform 0.5s ease";
  revealObserver.observe(card);
});

console.log(
  "%c📊 Customer Purchase Survey Analytics",
  "color:#6c63ff;font-size:16px;font-weight:bold;"
);
console.log(
  "%c  ELT Pipeline → Google Sheets → Power BI",
  "color:#9999bb;font-size:12px;"
);
