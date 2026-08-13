function renderLedgerTable(container, customers, onSelect) {
  const rows = customers
    .slice()
    .sort((a, b) => b.churn_probability - a.churn_probability)
    .map((c) => `
      <tr data-id="${c.id}" style="cursor:pointer">
        <td>
          <div class="customer-cell">
            <div class="customer-avatar">${initials(c.name || c.id)}</div>
            <div>
              <div>${c.name || c.id}</div>
              <div style="color:var(--text-200);font-size:0.75rem">${c.id}</div>
            </div>
          </div>
        </td>
        <td>${c.contract}</td>
        <td class="mono">${fmtCurrency(c.monthly_charges)}</td>
        <td>${c.tenure} mo</td>
        <td>
          <div style="display:flex;align-items:center;gap:8px">
            <div class="risk-bar-track">
              <div class="risk-bar-fill" style="width:${Math.round(c.churn_probability * 100)}%; background:${riskColorVar(c.risk_tier)}"></div>
            </div>
            <span class="mono" style="color:${riskColorVar(c.risk_tier)}">${fmtPct(c.churn_probability)}</span>
          </div>
        </td>
        <td><span class="badge ${riskClass(c.risk_tier)}">${c.risk_tier}</span></td>
      </tr>
    `)
    .join("");

  container.innerHTML = `
    <table class="ledger-table">
      <thead>
        <tr>
          <th>Customer</th><th>Contract</th><th>Monthly</th><th>Tenure</th><th>Churn Risk</th><th>Tier</th>
        </tr>
      </thead>
      <tbody>${rows}</tbody>
    </table>
  `;

  container.querySelectorAll("tbody tr").forEach((row) => {
    row.addEventListener("click", () => onSelect(row.dataset.id));
  });
}
