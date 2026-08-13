/* Chart.js is loaded from cdnjs in index.html */

function renderRiskDonut(ctx, customers) {
  const counts = { High: 0, Medium: 0, Low: 0 };
  customers.forEach((c) => counts[c.risk_tier]++);

  return new Chart(ctx, {
    type: "doughnut",
    data: {
      labels: ["High", "Medium", "Low"],
      datasets: [{
        data: [counts.High, counts.Medium, counts.Low],
        backgroundColor: ["#E1573F", "#E0A93E", "#33A382"],
        borderColor: "#1A1830",
        borderWidth: 3,
      }],
    },
    options: {
      cutout: "70%",
      plugins: { legend: { display: false } },
      maintainAspectRatio: false,
    },
  });
}

function renderRevenueBar(ctx, customers) {
  const byTier = { High: 0, Medium: 0, Low: 0 };
  customers.forEach((c) => (byTier[c.risk_tier] += c.monthly_charges));

  return new Chart(ctx, {
    type: "bar",
    data: {
      labels: ["High Risk", "Medium Risk", "Low Risk"],
      datasets: [{
        data: [byTier.High, byTier.Medium, byTier.Low],
        backgroundColor: ["#E1573F", "#E0A93E", "#33A382"],
        borderRadius: 6,
        maxBarThickness: 46,
      }],
    },
    options: {
      maintainAspectRatio: false,
      plugins: { legend: { display: false } },
      scales: {
        x: { grid: { display: false }, ticks: { color: "#AFA9C9" } },
        y: { grid: { color: "#34304F" }, ticks: { color: "#AFA9C9", callback: (v) => `₹${v}` } },
      },
    },
  });
}

function renderTrendLine(ctx) {
  const weeks = ["W1", "W2", "W3", "W4", "W5", "W6"];
  return new Chart(ctx, {
    type: "line",
    data: {
      labels: weeks,
      datasets: [
        {
          label: "High risk",
          data: [8, 9, 10, 11, 10, 9],
          borderColor: "#E1573F",
          backgroundColor: "rgba(225,87,63,0.1)",
          tension: 0.35, fill: true, pointRadius: 3,
        },
        {
          label: "Medium risk",
          data: [5, 6, 5, 6, 6, 7],
          borderColor: "#E0A93E",
          backgroundColor: "rgba(224,169,62,0.08)",
          tension: 0.35, fill: true, pointRadius: 3,
        },
      ],
    },
    options: {
      maintainAspectRatio: false,
      plugins: { legend: { labels: { color: "#AFA9C9" } } },
      scales: {
        x: { grid: { display: false }, ticks: { color: "#AFA9C9" } },
        y: { grid: { color: "#34304F" }, ticks: { color: "#AFA9C9" } },
      },
    },
  });
}
