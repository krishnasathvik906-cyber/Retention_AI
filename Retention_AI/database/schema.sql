-- Intervention Wallet — core schema (Postgres-flavored; also valid on SQLite via SQLAlchemy)

CREATE TABLE IF NOT EXISTS customers (
    id                  VARCHAR(32) PRIMARY KEY,      -- customerID from IBM Telco dataset
    name                VARCHAR(120),
    contract            VARCHAR(32),
    monthly_charges     NUMERIC(10,2),
    tenure              INTEGER,
    churn_probability   NUMERIC(5,4),
    risk_tier           VARCHAR(16) DEFAULT 'Unknown',
    last_scored_at      TIMESTAMPTZ
);

CREATE TABLE IF NOT EXISTS interventions (
    id                  SERIAL PRIMARY KEY,
    customer_id         VARCHAR(32) REFERENCES customers(id),
    action_type         VARCHAR(48) NOT NULL,          -- discount_offer | loyalty_call | plan_upgrade | retention_credit
    notes               TEXT,
    cost                NUMERIC(10,2) DEFAULT 0,
    status              VARCHAR(16) DEFAULT 'pending',  -- pending | approved | executed | rejected
    created_at          TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE IF NOT EXISTS wallet_transactions (
    id                  SERIAL PRIMARY KEY,
    customer_id         VARCHAR(32) REFERENCES customers(id),
    amount              NUMERIC(10,2) NOT NULL,         -- negative = debit, positive = credit
    transaction_type    VARCHAR(16) NOT NULL,           -- credit | debit
    description         TEXT,
    created_at          TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE IF NOT EXISTS shap_explanations (
    id                  SERIAL PRIMARY KEY,
    customer_id         VARCHAR(32) REFERENCES customers(id),
    feature             VARCHAR(64) NOT NULL,
    shap_value          NUMERIC(8,5) NOT NULL,
    computed_at         TIMESTAMPTZ DEFAULT now()
);

CREATE INDEX IF NOT EXISTS idx_interventions_customer ON interventions(customer_id);
CREATE INDEX IF NOT EXISTS idx_wallet_customer ON wallet_transactions(customer_id);
CREATE INDEX IF NOT EXISTS idx_customers_risk_tier ON customers(risk_tier);
