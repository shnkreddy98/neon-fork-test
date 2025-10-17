# Quick Start Guide

## Run the Application

```bash
# From the dvd-app directory
cd /Users/shashank/Documents/repos/neon-test/dvd-app
uv run python run.py
```

Then open your browser to: **http://localhost:5000**

## Verify Everything Works

```bash
cd /Users/shashank/Documents/repos/neon-test
uv run python dvd-app/verify.py
```

## Run Tests

```bash
cd /Users/shashank/Documents/repos/neon-test
uv run pytest dvd-app/ -v --ignore=dvd-app/test_e2e.py
```

Expected: **21 tests passed**

## What You'll See

The application displays:
- **Films** - 100 movies with ratings and prices
- **Actors** - 100 actors from the database
- **Customers** - 100 customer records
- **Categories** - 16 film categories
- **Rentals** - 100 recent rental transactions
- **Stores** - 2 store locations

## Troubleshooting

If you get database connection errors:
1. Check that `.env` file exists in `dvd-app/` directory
2. Verify credentials are correct
3. Ensure database is accessible from your network

If tests fail:
1. Run verification script first: `uv run python dvd-app/verify.py`
2. Check database connection
3. Ensure you're running from the correct directory

## Project Structure

```
dvd-app/
├── app.py              # Flask API server
├── db.py               # Database connection
├── models.py           # Data models
├── run.py              # Application launcher
├── verify.py           # Verification script
├── static/
│   └── index.html      # Frontend UI
└── test_*.py           # Test files
```

## Technologies Used

- Backend: Python Flask
- Database: PostgreSQL (Neon)
- Frontend: HTML/CSS/JavaScript
- Testing: pytest
