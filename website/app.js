"use strict";
(function () {
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

  /* Pause control: starts in the playing state. */
  var pauseBtn = document.getElementById("pause-motion");
  if (pauseBtn) {
    pauseBtn.addEventListener("click", function () {
      var paused = document.body.classList.toggle("paused");
      pauseBtn.setAttribute("aria-pressed", String(paused));
      pauseBtn.textContent = paused ? "Play motion" : "Pause motion";
    });
  }

  /* Reveal on scroll. The hidden state is added here, never in the markup,
     so every word stays visible if this script fails to run. */
  var revealTargets = document.querySelectorAll(
    ".section-head, .chapter-card, .ai-card, .worry-card, .rhythm-card, .rag, .numbers div"
  );
  if ("IntersectionObserver" in window && !reduceMotion.matches) {
    var revealObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("in-view");
          revealObserver.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });
    revealTargets.forEach(function (el) {
      el.classList.add("reveal");
      revealObserver.observe(el);
    });
    /* Safety net: nothing may stay hidden for long. */
    window.setTimeout(function () {
      revealTargets.forEach(function (el) { el.classList.add("in-view"); });
    }, 4000);
  }

  /* Pause looping animation while its section is off screen. */
  if ("IntersectionObserver" in window) {
    var zoneObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        entry.target.classList.toggle("offscreen", !entry.isIntersecting);
      });
    }, { threshold: 0.02 });
    document.querySelectorAll(".anim-zone").forEach(function (el) {
      zoneObserver.observe(el);
    });
  }

  /* 60 minute reset stepper. All panels are in the markup; script shows one. */
  var stepBtns = Array.prototype.slice.call(document.querySelectorAll(".step-btn"));
  var panels = Array.prototype.slice.call(document.querySelectorAll(".step-panel"));
  var bar = document.getElementById("progress-bar");
  var progressText = document.getElementById("progress-text");
  var prevBtn = document.getElementById("step-prev");
  var nextBtn = document.getElementById("step-next");
  var current = 0;

  function showStep(index) {
    current = Math.max(0, Math.min(index, panels.length - 1));
    panels.forEach(function (panel, i) { panel.hidden = i !== current; });
    stepBtns.forEach(function (btn, i) {
      btn.classList.toggle("is-active", i === current);
      btn.setAttribute("aria-pressed", String(i === current));
    });
    if (bar) { bar.style.width = ((current + 1) / panels.length * 100) + "%"; }
    if (progressText) {
      progressText.textContent = "Step " + (current + 1) + " of " + panels.length +
        ". About " + (60 - current * 10) + " minutes left.";
    }
    if (prevBtn) { prevBtn.disabled = current === 0; }
    if (nextBtn) {
      nextBtn.disabled = current === panels.length - 1;
      nextBtn.textContent = current === panels.length - 1 ? "Reset complete" : "Done, next step";
    }
  }
  if (panels.length && stepBtns.length) {
    stepBtns.forEach(function (btn, i) {
      btn.addEventListener("click", function () { showStep(i); });
    });
    if (prevBtn) { prevBtn.addEventListener("click", function () { showStep(current - 1); }); }
    if (nextBtn) { nextBtn.addEventListener("click", function () { showStep(current + 1); }); }
    showStep(0);
  }

  /* Threat picker. All panels are in the markup; script shows the chosen one
     and scrolls it into view. Without script, every panel stays readable. */
  var worryBtns = Array.prototype.slice.call(document.querySelectorAll(".worry-card"));
  var worryPanels = Array.prototype.slice.call(document.querySelectorAll(".worry-panel"));
  function showWorry(name, scroll) {
    worryPanels.forEach(function (panel) {
      panel.hidden = panel.getAttribute("data-worry-panel") !== name;
    });
    worryBtns.forEach(function (btn) {
      btn.setAttribute("aria-pressed", String(btn.getAttribute("data-worry") === name));
    });
    if (scroll) {
      var active = document.querySelector('[data-worry-panel="' + name + '"]');
      if (active) {
        active.scrollIntoView({ behavior: reduceMotion.matches ? "auto" : "smooth", block: "nearest" });
      }
    }
  }
  if (worryBtns.length && worryPanels.length) {
    worryBtns.forEach(function (btn) {
      btn.addEventListener("click", function () { showWorry(btn.getAttribute("data-worry"), true); });
    });
    showWorry("email", false);
  }
})();
