-- Migration: Create film_reviews table
-- Description: Adds a new table to store film reviews from customers

CREATE TABLE IF NOT EXISTS film_reviews (
    review_id SERIAL PRIMARY KEY,
    film_id INTEGER NOT NULL,
    customer_id INTEGER NOT NULL,
    rating INTEGER NOT NULL CHECK (rating >= 1 AND rating <= 5),
    review_text TEXT,
    review_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    last_update TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_film
        FOREIGN KEY (film_id)
        REFERENCES film (film_id)
        ON DELETE CASCADE,
    CONSTRAINT fk_customer
        FOREIGN KEY (customer_id)
        REFERENCES customer (customer_id)
        ON DELETE CASCADE
);

-- Create indexes for better query performance
CREATE INDEX idx_film_reviews_film_id ON film_reviews(film_id);
CREATE INDEX idx_film_reviews_customer_id ON film_reviews(customer_id);
CREATE INDEX idx_film_reviews_rating ON film_reviews(rating);

-- Add a trigger to update last_update timestamp
CREATE OR REPLACE FUNCTION update_film_reviews_last_update()
RETURNS TRIGGER AS $$
BEGIN
    NEW.last_update = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trigger_update_film_reviews_last_update
    BEFORE UPDATE ON film_reviews
    FOR EACH ROW
    EXECUTE FUNCTION update_film_reviews_last_update();

-- Add some sample data (optional - uncomment to use)
-- INSERT INTO film_reviews (film_id, customer_id, rating, review_text) VALUES
-- (1, 1, 5, 'Absolutely fantastic film! The storyline was captivating and the acting was superb.'),
-- (1, 2, 4, 'Great movie, would definitely recommend to friends and family.'),
-- (2, 1, 3, 'It was okay, nothing special but watchable.');
