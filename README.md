# DVD Rental Database - Neon Loader

This project loads the classic PostgreSQL DVD Rental sample database into a Neon PostgreSQL instance.

## Database Overview

The DVD Rental database contains 15 tables with sample data for a fictional DVD rental store:

- **Core Tables**: `film`, `actor`, `category`, `language`
- **Location Data**: `country`, `city`, `address`
- **Business Data**: `store`, `staff`, `customer`, `inventory`, `rental`, `payment`
- **Junction Tables**: `film_actor`, `film_category`

**Total Records Loaded**: ~39,000 records across all tables

## Prerequisites

- Python 3.13+
- uv (Python package manager)
- Neon PostgreSQL database instance

## Installation

1. Install dependencies:
```bash
uv sync
```

## Usage

Run the loader script:

```bash
uv run python load_dvdrental.py
```

The script will:
1. Parse the PostgreSQL dump file (`dvdrental/restore.sql`)
2. Create all database schemas (tables, views, functions, sequences, etc.)
3. Load data from `.dat` files with automatic retry for foreign key dependencies
4. Create indexes and constraints
5. Set up triggers

## Database Statistics

After successful load, you should see:

| Table | Records |
|-------|---------|
| actor | 200 |
| film | 1,000 |
| customer | 599 |
| rental | 16,044 |
| payment | 14,596 |
| inventory | 4,581 |
| category | 16 |
| language | 6 |
| address | 603 |
| city | 600 |
| country | 109 |
| staff | 2 |
| store | 2 |
| film_actor | 5,462 |
| film_category | 1,000 |

## Features

- **Automatic FK Dependency Resolution**: The script automatically retries loading tables that fail due to foreign key constraints
- **Progress Tracking**: Real-time progress updates during the load process
- **Error Handling**: Continues loading even if some statements fail, with detailed error reporting
- **PostgreSQL Compatibility**: Handles pg_dump format with separate data files

## Connection String

The script connects to Neon using the connection string defined in `load_dvdrental.py`.

**Note**: For production use, move credentials to environment variables.

## Project Structure

```
.
├── dvdrental/              # PostgreSQL dump directory
│   ├── restore.sql         # Main SQL schema and COPY commands
│   ├── *.dat              # Data files (tab-separated)
│   └── toc.dat            # Table of contents
├── load_dvdrental.py      # Main loader script
├── pyproject.toml         # Project dependencies
└── README.md             # This file
```

## License

The DVD Rental database is a sample database provided by PostgreSQL Tutorial.
