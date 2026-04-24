CREATE TABLE IF NOT EXISTS wired_articles (
    id SERIAL PRIMARY KEY,
    title TEXT NOT NULL,
    url TEXT UNIQUE NOT NULL,
    description TEXT,
    author TEXT,
    scraped_at TIMESTAMP,
    source TEXT
);
