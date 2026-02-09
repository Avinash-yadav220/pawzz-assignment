
CREATE TABLE listings (
    id SERIAL PRIMARY KEY,
    business_name VARCHAR(255),
    phone_primary VARCHAR(20),
    status VARCHAR(20) DEFAULT 'DRAFT'
);
CREATE TABLE audit_logs (
    log_id SERIAL PRIMARY KEY,
    listing_id INT,
    change_type VARCHAR(50),
    timestamp TIMESTAMP
);
