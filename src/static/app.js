/* SkillScope — client helpers.
 * Session 3 owns the skills-demand chart logic below. Chart.js + HTMX are
 * loaded from base.html. The skills partial sets window.__chartData and calls
 * initSkillsChart(); we also re-init after every HTMX swap as a safety net.
 */

// Category → color, so bars are readable at a glance and stable across roles.
const CATEGORY_COLORS = {
  "Programming": "#2563eb",
  "Web Framework": "#0ea5e9",
  "ML Framework": "#7c3aed",
  "GenAI": "#9333ea",
  "Automation": "#db2777",
  "Data Engineering": "#0d9488",
  "Database": "#0891b2",
  "Cloud": "#ea580c",
  "MLOps": "#65a30d",
  "Monitoring": "#84cc16",
  "Infrastructure": "#475569",
  "Productivity": "#ca8a04",
  "Visualization": "#10b981",
  "Analytics": "#f59e0b",
  "Process": "#6b7280",
};

function colorFor(category) {
  return CATEGORY_COLORS[category] || "#94a3b8";
}

// Single live chart instance; destroy before re-creating to avoid leaks.
let _skillsChart = null;

function initSkillsChart(canvasId, data) {
  const canvas = document.getElementById(canvasId);
  if (!canvas || !window.Chart) return;

  if (_skillsChart) {
    _skillsChart.destroy();
    _skillsChart = null;
  }

  const labels = data.map((d) => d.skill);
  const values = data.map((d) => d.pct);
  const colors = data.map((d) => colorFor(d.category));

  _skillsChart = new Chart(canvas, {
    type: "bar",
    data: {
      labels,
      datasets: [
        {
          label: "% of listings",
          data: values,
          backgroundColor: colors,
          borderRadius: 4,
          maxBarThickness: 22,
        },
      ],
    },
    options: {
      indexAxis: "y",
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: { display: false },
        tooltip: {
          callbacks: {
            label: (ctx) => {
              const d = data[ctx.dataIndex];
              return ` ${d.pct}%  ·  ${d.count} listings  ·  ${d.category}`;
            },
          },
        },
      },
      scales: {
        x: {
          beginAtZero: true,
          max: 100,
          ticks: { callback: (v) => v + "%" },
          grid: { color: "#f1f5f9" },
        },
        y: { grid: { display: false } },
      },
    },
  });
}

// Re-init from whatever the latest partial injected.
function _renderFromWindow() {
  if (Array.isArray(window.__chartData)) {
    initSkillsChart("skills-chart", window.__chartData);
  }
}

document.addEventListener("DOMContentLoaded", _renderFromWindow);
if (window.htmx) {
  htmx.on("htmx:afterSwap", _renderFromWindow);
}

// --- Skills page: role tabs -------------------------------------------------
// Tabs carry data-role. Clicking one updates the hidden role input, restyles
// the tabs, toggles the overlap section, then nudges the filter form so HTMX
// refetches the chart with the new role.
document.addEventListener("click", (e) => {
  const tab = e.target.closest("[data-role]");
  if (!tab) return;

  const role = tab.getAttribute("data-role");
  const form = document.getElementById("filters");
  const hidden = document.getElementById("role-input");
  if (!form || !hidden) return;

  hidden.value = role;

  document.querySelectorAll("[data-role]").forEach((t) => {
    const active = t === tab;
    t.classList.toggle("bg-blue-600", active);
    t.classList.toggle("text-white", active);
    t.classList.toggle("text-slate-600", !active);
    t.classList.toggle("hover:bg-slate-100", !active);
  });

  const overlap = document.getElementById("overlap-section");
  if (overlap) overlap.classList.toggle("hidden", role !== "both");

  if (window.htmx) htmx.trigger(form, "change");
});
