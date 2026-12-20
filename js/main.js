document.addEventListener("DOMContentLoaded", function () {
  // Render all chart modules
  window.renderEDASection();
  window.renderModelingSection();
  window.renderSHAPSection();

  // Tab navigation
  const navButtons = document.querySelectorAll(".nav-btn");
  const sections = document.querySelectorAll(".section-block");

  navButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
      const target = btn.getAttribute("data-target");

      navButtons.forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");

      if (target === "all") {
        sections.forEach((sec) => sec.classList.add("active"));
      } else {
        sections.forEach((sec) => {
          if (sec.id === target) {
            sec.classList.add("active");
          } else {
            sec.classList.remove("active");
          }
        });
      }

      // Ensure Plotly recalculates dimensions for newly visible containers
      setTimeout(() => {
        document.querySelectorAll(".plot-container").forEach((el) => {
          if (el.offsetParent !== null) {
            Plotly.Plots.resize(el);
          }
        });
      }, 60);
    });
  });
});
