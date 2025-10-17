# Film Reviews API Documentation

## Overview
The Film Reviews feature allows customers to rate and review films in the DVD rental database. This document describes the database schema and API endpoints for managing film reviews.

## Database Schema

### Table: `film_reviews`

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `review_id` | SERIAL | PRIMARY KEY | Unique identifier for the review |
| `film_id` | INTEGER | NOT NULL, FOREIGN KEY → film(film_id) | Reference to the film being reviewed |
| `customer_id` | INTEGER | NOT NULL, FOREIGN KEY → customer(customer_id) | Reference to the customer who wrote the review |
| `rating` | INTEGER | NOT NULL, CHECK (1-5) | Star rating from 1 to 5 |
| `review_text` | TEXT | NULLABLE | Optional review text/comments |
| `review_date` | TIMESTAMP | NOT NULL, DEFAULT CURRENT_TIMESTAMP | When the review was created |
| `last_update` | TIMESTAMP | NOT NULL, DEFAULT CURRENT_TIMESTAMP | When the review was last updated |

### Indexes
- `idx_film_reviews_film_id` - Optimizes queries by film
- `idx_film_reviews_customer_id` - Optimizes queries by customer
- `idx_film_reviews_rating` - Optimizes rating-based queries

## API Endpoints

### Get All Reviews
**GET** `/api/reviews`

Returns a list of all film reviews with customer and film details.

**Response:**
```json
[
  {
    "review_id": 1,
    "film_id": 1,
    "customer_id": 1,
    "rating": 5,
    "review_text": "Absolutely fantastic film!",
    "review_date": "2024-01-15T10:30:00",
    "film_title": "Academy Dinosaur",
    "customer_name": "Mary Smith"
  }
]
```

### Get Reviews for a Film
**GET** `/api/films/{film_id}/reviews`

Returns all reviews for a specific film.

**Response:**
```json
[
  {
    "review_id": 1,
    "customer_id": 1,
    "rating": 5,
    "review_text": "Absolutely fantastic film!",
    "review_date": "2024-01-15T10:30:00",
    "customer_name": "Mary Smith"
  }
]
```

### Get Average Rating for a Film
**GET** `/api/films/{film_id}/rating`

Returns the average rating and review count for a specific film.

**Response:**
```json
{
  "average_rating": 4.25,
  "review_count": 12
}
```

### Get Reviews by a Customer
**GET** `/api/customers/{customer_id}/reviews`

Returns all reviews written by a specific customer.

**Response:**
```json
[
  {
    "review_id": 1,
    "film_id": 1,
    "rating": 5,
    "review_text": "Absolutely fantastic film!",
    "review_date": "2024-01-15T10:30:00",
    "film_title": "Academy Dinosaur"
  }
]
```

### Create a Review
**POST** `/api/reviews`

Creates a new film review.

**Request Body:**
```json
{
  "film_id": 1,
  "customer_id": 1,
  "rating": 5,
  "review_text": "Absolutely fantastic film!"
}
```

**Validation:**
- `film_id`: Required, must exist in the database
- `customer_id`: Required, must exist in the database
- `rating`: Required, must be an integer between 1 and 5
- `review_text`: Optional

**Response:** (201 Created)
```json
{
  "review_id": 1,
  "film_id": 1,
  "customer_id": 1,
  "rating": 5,
  "review_text": "Absolutely fantastic film!",
  "review_date": "2024-01-15T10:30:00"
}
```

### Update a Review
**PUT** `/api/reviews/{review_id}`

Updates an existing film review.

**Request Body:**
```json
{
  "rating": 4,
  "review_text": "Updated review text"
}
```

**Validation:**
- `rating`: Required, must be an integer between 1 and 5
- `review_text`: Required

**Response:**
```json
{
  "review_id": 1,
  "film_id": 1,
  "customer_id": 1,
  "rating": 4,
  "review_text": "Updated review text",
  "review_date": "2024-01-15T10:30:00",
  "last_update": "2024-01-16T14:45:00"
}
```

### Delete a Review
**DELETE** `/api/reviews/{review_id}`

Deletes a film review.

**Response:**
```json
{
  "message": "Review deleted successfully",
  "review_id": 1
}
```

## Setup Instructions

### 1. Run the Migration
To create the `film_reviews` table in your database:

```bash
python run_migration.py
```

### 2. Test the API
You can test the endpoints using curl or any HTTP client:

```bash
# Get all reviews
curl http://localhost:5050/api/reviews

# Get reviews for a specific film
curl http://localhost:5050/api/films/1/reviews

# Get average rating for a film
curl http://localhost:5050/api/films/1/rating

# Create a new review
curl -X POST http://localhost:5050/api/reviews \
  -H "Content-Type: application/json" \
  -d '{
    "film_id": 1,
    "customer_id": 1,
    "rating": 5,
    "review_text": "Great movie!"
  }'
```

## Error Handling

All endpoints return appropriate HTTP status codes and error messages:

- **200 OK**: Successful GET request
- **201 Created**: Successful POST request
- **400 Bad Request**: Invalid input data
- **404 Not Found**: Resource not found
- **500 Internal Server Error**: Database or server error

**Error Response Format:**
```json
{
  "error": "Error message description"
}
```

## Features

1. **Rating System**: 1-5 star ratings with database validation
2. **Review Text**: Optional text reviews for detailed feedback
3. **Timestamps**: Automatic tracking of creation and update times
4. **Relationships**: Foreign key constraints ensure data integrity
5. **Average Ratings**: Quick access to aggregate rating statistics
6. **Cascading Deletes**: Reviews are automatically deleted when films or customers are removed
