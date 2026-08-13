async function boot() {
  const [customers, interventions] = await Promise.all([Api.getCustomers(), Api.getInterventions()]);

  // Portfolio wallet balance = mock treasury figure minus spent-on-pending interventions
  const spent = interventions.filter((i) => i.status !== "rejected").reduce((s, i) => s + (i.cost || 0), 0);
  renderWalletCard(document.getElementById("wallet-card-slot"), {
    balance: 50000 - spent,
    spent_this_month: spent,
    customer_id: "PORTFOLIO",
  });

  renderKpis(document.getElementById("kpi-row"), customers, interventions);

  document.getElementById("nav-customer-count").textContent = customers.length;
  document.getElementById("nav-intervention-count").textContent = interventions.length;

  renderLedgerTable(document.getElementById("ledger-table-slot"), customers, async (customerId) => {
    const idx = customers.findIndex((c) => c.id === customerId);
    const drivers = await Api.getShap(idx >= 0 ? idx : 0);
    const customer = customers.find((c) => c.id === customerId);
    renderShapPanel(document.getElementById("shap-panel-slot"), drivers, customer ? customer.name : customerId);
  });

  renderReceiptList(document.getElementById("receipt-list-slot"), interventions, customers);

  // Default SHAP panel: highest-risk customer
  const topRisk = customers.slice().sort((a, b) => b.churn_probability - a.churn_probability)[0];
  if (topRisk) {
    const drivers = await Api.getShap(0);
    renderShapPanel(document.getElementById("shap-panel-slot"), drivers, topRisk.name || topRisk.id);
  }

  // Charts
  renderRiskDonut(document.getElementById("chart-donut"), customers);
  renderRevenueBar(document.getElementById("chart-bar"), customers);
  renderTrendLine(document.getElementById("chart-trend"));
}

document.addEventListener("DOMContentLoaded", boot);
