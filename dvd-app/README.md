# DVD Rental Database Viewer

A full-stack web application to view and explore the DVD Rental database.

## Features

- **Films**: Browse all available films with details like title, rating, rental rate, and length
- **Actors**: View all actors in the database
- **Customers**: See customer information and status
- **Categories**: Browse film categories
- **Rentals**: View recent rental transactions
- **Stores**: See store locations

## Tech Stack

- **Backend**: Python Flask with REST API
- **Database**: PostgreSQL (Neon)
- **Frontend**: HTML, CSS, JavaScript (vanilla)
- **Testing**: pytest

## Project Structure

```
dvd-app/
├── app.py                  # Flask application with API endpoints
├── db.py                   # Database connection module
├── models.py               # Data models for database tables
├── run.py                  # Application runner script
├── .env                    # Database configuration
├── static/
│   └── index.html          # Frontend UI
├── test_db.py              # Database connection tests
├── test_models.py          # Data model tests
├── test_app.py             # API endpoint tests
└── test_integration.py     # Full-stack integration tests
```

## Setup

1. Install dependencies:
```bash
cd /Users/shashank/Documents/repos/neon-test
uv sync
```

2. Configure database connection in `.env`:
```
user=neondb_owner
password=your_password
host=your-host.neon.tech
database=neondb
```

## Running the Application

Start the server:
```bash
cd dvd-app
uv run python run.py
```

Then open your browser and navigate to:
```
http://localhost:5000
```

## Running Tests

Run all tests:
```bash
cd /Users/shashank/Documents/repos/neon-test
uv run pytest dvd-app/ -v --ignore=dvd-app/test_e2e.py
```

Run specific test suites:
```bash
# Database tests
uv run pytest dvd-app/test_db.py -v

# Model tests
uv run pytest dvd-app/test_models.py -v

# API tests
uv run pytest dvd-app/test_app.py -v

# Integration tests
uv run pytest dvd-app/test_integration.py -v
```

## API Endpoints

- `GET /api/films` - Get all films (limit 100)
- `GET /api/films/<id>` - Get a specific film
- `GET /api/actors` - Get all actors (limit 100)
- `GET /api/actors/<id>/films` - Get films for a specific actor
- `GET /api/customers` - Get all customers (limit 100)
- `GET /api/categories` - Get all categories
- `GET /api/categories/<id>/films` - Get films in a category
- `GET /api/rentals` - Get recent rentals (limit 100)
- `GET /api/stores` - Get all stores

## Database Schema

The application uses the standard DVD Rental sample database with the following main tables:

- **film**: Movie information
- **actor**: Actor information
- **customer**: Customer records
- **category**: Film categories
- **rental**: Rental transactions
- **store**: Store locations
- **inventory**: Film inventory
- **payment**: Payment records

## Test Coverage

- ✅ Database connection tests
- ✅ Data model tests
- ✅ API endpoint tests
- ✅ Full-stack integration tests

All 21 tests pass successfully.
