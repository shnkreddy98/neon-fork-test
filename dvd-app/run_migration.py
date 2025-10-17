"""Script to run database migrations."""
import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()


def run_migration(migration_file):
    """Run a specific migration file."""
    # Read the migration file
    with open(migration_file, 'r') as f:
        sql = f.read()

    # Connect to the database
    conn = psycopg2.connect(
        host=os.getenv('HOST'),
        database=os.getenv('DATABASE'),
        user=os.getenv('DB_USER'),
        password=os.getenv('PASSWORD'),
        sslmode='require'
    )

    try:
        with conn.cursor() as cur:
            # Execute the migration
            cur.execute(sql)
            conn.commit()
            print(f"✓ Successfully ran migration: {migration_file}")
    except Exception as e:
        conn.rollback()
        print(f"✗ Error running migration {migration_file}: {e}")
        raise
    finally:
        conn.close()


if __name__ == '__main__':
    # Run all migrations in the migrations directory
    migrations_dir = './migrations'
    migration_files = sorted([
        os.path.join(migrations_dir, f)
        for f in os.listdir(migrations_dir)
        if f.endswith('.sql')
    ])

    print(f"Running {len(migration_files)} migration(s)...\n")

    for migration_file in migration_files:
        run_migration(migration_file)

    print("\n✓ All migrations completed successfully!")
