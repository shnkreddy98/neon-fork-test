# Quick Start Guide - Film Reviews Feature

## Setup (One-Time)

Run the database migration to create the film_reviews table:

```bash
python run_migration.py
```

You should see:
```
✓ Successfully ran migration: ./migrations/001_create_film_reviews.sql
✓ All migrations completed successfully!
```

## Using the API

### Start the Application
```bash
python app.py
```

The API will be available at: `http://localhost:5050`

### Quick Test Commands

#### 1. View All Reviews
```bash
curl http://localhost:5050/api/reviews
```

#### 2. Get Reviews for a Specific Film
```bash
curl http://localhost:5050/api/films/1/reviews
```

#### 3. Get Average Rating for a Film
```bash
curl http://localhost:5050/api/films/1/rating
```

#### 4. Create a New Review
```bash
curl -X POST http://localhost:5050/api/reviews \
  -H 'Content-Type: application/json' \
  -d @- <<'EOF'
{
  "film_id": 1,
  "customer_id": 1,
  "rating": 5,
  "review_text": "Excellent movie!"
}
EOF
```

#### 5. Update a Review
```bash
curl -X PUT http://localhost:5050/api/reviews/1 \
  -H 'Content-Type: application/json' \
  -d @- <<'EOF'
{
  "rating": 4,
  "review_text": "Very good movie!"
}
EOF
```

#### 6. Delete a Review
```bash
curl -X DELETE http://localhost:5050/api/reviews/1
```

#### 7. Get Reviews by Customer
```bash
curl http://localhost:5050/api/customers/1/reviews
```

## API Response Examples

### Get All Reviews
```json
[
  {
    "review_id": 1,
    "film_id": 1,
    "customer_id": 1,
    "rating": 5,
    "review_text": "Absolutely fantastic film!",
    "review_date": "Fri, 17 Oct 2025 03:10:44 GMT",
    "film_title": "Academy Dinosaur",
    "customer_name": "Mary Smith"
  }
]
```

### Get Average Rating
```json
{
  "average_rating": "4.50",
  "review_count": 2
}
```

## Testing with Python

```python
from models import FilmReview

# Create a review
review = FilmReview.create(
    film_id=1,
    customer_id=1,
    rating=5,
    review_text="Great movie!"
)

# Get all reviews for a film
reviews = FilmReview.get_by_film(1)

# Get average rating
rating = FilmReview.get_average_rating(1)

# Update a review
updated = FilmReview.update(1, 4, "Updated review text")

# Delete a review
FilmReview.delete(1)
```

## Validation Rules

- **film_id**: Required, must exist in the database
- **customer_id**: Required, must exist in the database
- **rating**: Required, must be an integer between 1 and 5
- **review_text**: Optional, can be null

## Error Responses

### 400 Bad Request
```json
{
  "error": "Missing required fields: film_id, customer_id, rating"
}
```

### 404 Not Found
```json
{
  "error": "Review not found"
}
```

### 500 Internal Server Error
```json
{
  "error": "Error message description"
}
```

## Database Schema

```sql
CREATE TABLE film_reviews (
    review_id SERIAL PRIMARY KEY,
    film_id INTEGER NOT NULL,
    customer_id INTEGER NOT NULL,
    rating INTEGER NOT NULL CHECK (rating >= 1 AND rating <= 5),
    review_text TEXT,
    review_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    last_update TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (film_id) REFERENCES film (film_id) ON DELETE CASCADE,
    FOREIGN KEY (customer_id) REFERENCES customer (customer_id) ON DELETE CASCADE
);
```

## Need More Details?

- **Full API Documentation**: See `FILM_REVIEWS_API.md`
- **Implementation Details**: See `IMPLEMENTATION_SUMMARY.md`
- **Migration SQL**: See `migrations/001_create_film_reviews.sql`

## Troubleshooting

### Migration Fails
- Check your `.env` file has correct database credentials
- Ensure the database is accessible
- Check if the table already exists

### API Returns 500 Error
- Check Flask console for detailed error messages
- Verify database connection is working
- Ensure the migration has been run

### Reviews Not Showing Up
- Verify the migration created the table:
  ```python
  from db import execute_query
  result = execute_query("SELECT COUNT(*) FROM film_reviews")
  print(result)
  ```
