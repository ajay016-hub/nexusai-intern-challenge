
CREATE TABLE call_records (
    id SERIAL PRIMARY KEY,
    customer_phone TEXT NOT NULL,
    channel TEXT NOT NULL,
    transcript TEXT,
    ai_response TEXT,
    outcome TEXT CHECK (outcome IN ('resolved','escalated','failed')),
    confidence_score FLOAT CHECK (confidence_score BETWEEN 0 AND 1),
    csat_score INTEGER CHECK (csat_score BETWEEN 1 AND 5),
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    duration INTEGER
);

-- Index 1: fast lookup for customer history
CREATE INDEX idx_phone ON call_records(customer_phone);

-- Index 2: used for time-based analytics
CREATE INDEX idx_timestamp ON call_records(timestamp);

-- Index 3: useful for analyzing outcomes
CREATE INDEX idx_outcome ON call_records(outcome);