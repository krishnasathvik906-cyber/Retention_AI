function kpiCard({ label, value, delta, direction }) {
  return `
    <div class="kpi-card">
      <div class="kpi-label">${label}</div>
      <div class="kpi-value mono">${value}</div>
      ${delta ? `<div class="kpi-delta ${direction}">${delta}</div>` : ""}
    </div>
  `;
}

function renderKpis(container, customers, interventions) {
  const total = customers.length;
  const high = customers.filter((c) => c.risk_tier === "High").length;
  const avgProb = customers.reduce((s, c) => s + c.churn_probability, 0) / total;
  const revenueAtRisk = customers
    .filter((c) => c.risk_tier === "High")
    .reduce((s, c) => s + c.monthly_charges, 0);
  const pending = interventions.filter((i) => i.status === "pending").length;
  const executed = interventions.filter((i) => i.status === "executed").length;

  container.innerHTML = [
    kpiCard({ label: "Total Customers", value: total, delta: "Monitored portfolio", direction: "neutral" }),
    kpiCard({ label: "High Risk", value: high, delta: `${fmtPct(high / total)} of portfolio`, direction: "up" }),
    kpiCard({ label: "Avg Churn Probability", value: fmtPct(avgProb), delta: "Across active portfolio", direction: "neutral" }),
    kpiCard({ label: "Revenue at Risk", value: fmtCurrency(revenueAtRisk), delta: "Monthly recurring exposure", direction: "up" }),
    kpiCard({ label: "Actions Pending", value: pending, delta: "Awaiting approval", direction: "neutral" }),
    kpiCard({ label: "Customers Saved", value: executed, delta: "Actions executed", direction: "down" }),
  ].join("");
}
