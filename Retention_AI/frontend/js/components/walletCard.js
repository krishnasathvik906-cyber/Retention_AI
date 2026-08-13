function renderWalletCard(container, wallet) {
  container.innerHTML = `
    <div class="wallet-card">
      <div class="wallet-top">
        <div>
          <div class="wallet-label">Retention Wallet</div>
        </div>
        <div class="wallet-chip"></div>
      </div>
      <div class="wallet-balance">
        <span class="currency mono">₹</span><span class="amount mono">${Number(wallet.balance).toLocaleString("en-IN")}</span>
      </div>
      <div class="wallet-bottom">
        <div class="wallet-number mono">•••• INTV · ${wallet.customer_id || "PORTFOLIO"}</div>
        <div class="wallet-meta">Spent this month<br><strong>${fmtCurrency(wallet.spent_this_month ?? 3200)}</strong></div>
      </div>
    </div>
  `;
}
