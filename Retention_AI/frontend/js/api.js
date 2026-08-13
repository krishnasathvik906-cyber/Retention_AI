/* Thin fetch wrapper around the FastAPI backend, with a demo-data fallback
   so the dashboard is always presentable even with no backend running. */

window.API_BASE = window.API_BASE || "http://localhost:8000";

const DEMO_CUSTOMERS = [
  { id: "7590-VHVEG", name: "A. Rao", contract: "Month-to-month", monthly_charges: 1289, tenure: 2, churn_probability: 0.82, risk_tier: "High" },
  { id: "5575-GNVDE", name: "P. Nair", contract: "One year", monthly_charges: 899, tenure: 34, churn_probability: 0.24, risk_tier: "Low" },
  { id: "3668-QPYBK", name: "S. Iyer", contract: "Month-to-month", monthly_charges: 1050, tenure: 4, churn_probability: 0.71, risk_tier: "High" },
  { id: "7795-CFOCW", name: "R. Mehta", contract: "Two year", monthly_charges: 1420, tenure: 61, churn_probability: 0.11, risk_tier: "Low" },
  { id: "9237-HQITU", name: "K. Bose", contract: "Month-to-month", monthly_charges: 995, tenure: 8, churn_probability: 0.63, risk_tier: "Medium" },
  { id: "9305-CDSKC", name: "N. Verma", contract: "Month-to-month", monthly_charges: 1155, tenure: 3, churn_probability: 0.77, risk_tier: "High" },
  { id: "1452-KIOVK", name: "T. Das", contract: "One year", monthly_charges: 780, tenure: 19, churn_probability: 0.35, risk_tier: "Medium" },
  { id: "6713-OKOMC", name: "M. Pillai", contract: "Two year", monthly_charges: 610, tenure: 52, churn_probability: 0.08, risk_tier: "Low" },
];

const DEMO_INTERVENTIONS = [
  { id: 1, customer_id: "7590-VHVEG", action_type: "discount_offer", cost: 500, status: "pending" },
  { id: 2, customer_id: "3668-QPYBK", action_type: "loyalty_call", cost: 0, status: "executed" },
  { id: 3, customer_id: "9305-CDSKC", action_type: "plan_upgrade", cost: 750, status: "approved" },
  { id: 4, customer_id: "9237-HQITU", action_type: "retention_credit", cost: 300, status: "pending" },
];

const DEMO_SHAP = [
  { feature: "Contract_MonthToMonth", shap_value: 0.31, direction: "increases_risk" },
  { feature: "tenure", shap_value: -0.24, direction: "decreases_risk" },
  { feature: "MonthlyCharges", shap_value: 0.19, direction: "increases_risk" },
  { feature: "TechSupport_No", shap_value: 0.14, direction: "increases_risk" },
  { feature: "OnlineSecurity_No", shap_value: 0.11, direction: "increases_risk" },
  { feature: "PaymentMethod_ElectronicCheck", shap_value: 0.08, direction: "increases_risk" },
];

async function safeFetch(path, opts) {
  try {
    const res = await fetch(`${window.API_BASE}${path}`, opts);
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return await res.json();
  } catch (err) {
    console.warn(`[api] falling back to demo data for ${path}:`, err.message);
    return null;
  }
}

const Api = {
  async getCustomers() {
    return (await safeFetch("/api/customers")) || DEMO_CUSTOMERS;
  },
  async getInterventions() {
    return (await safeFetch("/api/interventions")) || DEMO_INTERVENTIONS;
  },
  async getShap(customerIndex) {
    const result = await safeFetch(`/api/predict/shap/${customerIndex}`);
    return result ? result.top_drivers : DEMO_SHAP;
  },
  async predictChurn(customerPayload) {
    const result = await safeFetch("/api/predict/churn", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(customerPayload),
    });
    return result || { churn_probability: 0.5, risk_tier: "Medium", hybrid_model_probability: 0.5, xgboost_probability: 0.5 };
  },
  async getWallet(customerId) {
    const result = await safeFetch(`/api/wallet/${customerId}`);
    return result || { customer_id: customerId, balance: 4200, transactions: [] };
  },
};
