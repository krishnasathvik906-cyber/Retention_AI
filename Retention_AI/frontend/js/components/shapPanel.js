function renderShapPanel(container, drivers, customerLabel) {
  const rows = drivers
    .map((d) => {
      const isPos = d.direction === "increases_risk" || d.shap_value > 0;
      const width = Math.min(Math.abs(d.shap_value) * 140, 70);
      return `
        <div class="shap-row">
          <div>${d.feature}</div>
          <div class="shap-track">
            <div class="shap-fill ${isPos ? "pos" : "neg"}" style="width:${width}px"></div>
          </div>
          <div class="shap-value" style="color:${isPos ? "var(--coral)" : "var(--teal)"}">${d.shap_value > 0 ? "+" : ""}${d.shap_value.toFixed(2)}</div>
        </div>
      `;
    })
    .join("");

  container.innerHTML = `
    <div class="panel-head">
      <div>
        <div class="panel-title">Why this score — ${customerLabel}</div>
        <div class="panel-sub">SHAP feature contributions (XGBoost TreeExplainer)</div>
      </div>
    </div>
    ${rows}
  `;
}
