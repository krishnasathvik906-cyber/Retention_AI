INSERT INTO customers (id, name, contract, monthly_charges, tenure, churn_probability, risk_tier) VALUES
('7590-VHVEG', 'A. Rao',   'Month-to-month', 1289, 2,  0.82, 'High'),
('5575-GNVDE', 'P. Nair',  'One year',        899, 34, 0.24, 'Low'),
('3668-QPYBK', 'S. Iyer',  'Month-to-month', 1050, 4,  0.71, 'High'),
('7795-CFOCW', 'R. Mehta', 'Two year',       1420, 61, 0.11, 'Low')
ON CONFLICT (id) DO NOTHING;

INSERT INTO wallet_transactions (customer_id, amount, transaction_type, description) VALUES
('7590-VHVEG', -500, 'debit', 'Discount offer issued'),
('3668-QPYBK', -0,   'debit', 'Loyalty call — no cost'),
('7795-CFOCW', 200,  'credit', 'Budget top-up');
