const ACTION_LABELS = {
  discount_offer: "Discount offer",
  loyalty_call: "Loyalty call",
  plan_upgrade: "Plan upgrade",
  retention_credit: "Retention credit",
};

function renderReceiptList(container, interventions, customers) {
  const rows = interventions
    .map((i) => {
      const customer = customers.find((c) => c.id === i.customer_id);
      const label = ACTION_LABELS[i.action_type] || i.action_type;
      const isDebit = i.cost > 0;
      return `
        <div class="receipt-row">
          <div class="receipt-desc">
            <strong>${label}</strong> — ${customer ? customer.name : i.customer_id}
            <div style="color:var(--text-200);font-size:0.75rem;text-transform:capitalize">${i.status}</div>
          </div>
          <div class="receipt-amount ${isDebit ? "debit" : "credit"}">
            ${isDebit ? "-" : "+"}${fmtCurrency(i.cost || 0)}
          </div>
        </div>
      `;
    })
    .join("");

  container.innerHTML = `<div class="receipt-list">${rows || '<div class="empty-state">No interventions yet.</div>'}</div>`;
}
