const fmtCurrency = (n) => `₹${Number(n).toLocaleString("en-IN", { maximumFractionDigits: 0 })}`;
const fmtPct = (n) => `${Math.round(n * 100)}%`;

function riskColorVar(tier) {
  if (tier === "High") return "var(--coral)";
  if (tier === "Medium") return "var(--amber)";
  return "var(--teal)";
}

function riskClass(tier) {
  return tier.toLowerCase();
}

function initials(name) {
  return name.split(" ").map((p) => p[0]).join("").slice(0, 2).toUpperCase();
}
