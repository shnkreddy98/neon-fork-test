#!/usr/bin/env python3
"""
Script to load the DVD Rental database dump into Neon PostgreSQL.
This script properly handles COPY commands for remote database loading.
"""
import re
import psycopg2
from pathlib import Path
import sys

NEON_CONNECTION_STRING = "postgresql://neondb_owner:npg_oJImYKxGh5q0@ep-proud-darkness-af4fvemg-pooler.c-2.us-west-2.aws.neon.tech/neondb?sslmode=require"

def split_sql_statements(sql_content):
    """
    Split SQL content into individual statements, handling dollar-quoted strings properly.
    Also removes COPY FROM stdin statements (replaced with COPY FROM file statements).
    """
    # First, remove the COPY FROM stdin ... \. patterns since we'll use the file-based COPY instead
    # Pattern: COPY ... FROM stdin;\n\.\nCOPY ... FROM 'file';
    sql_content = re.sub(r'COPY\s+[^\n]+FROM\s+stdin;\s*\n\\\.\s*\n', '', sql_content, flags=re.IGNORECASE)

    statements = []
    current = []
    in_dollar_quote = False
    dollar_tag = None

    lines = sql_content.split('\n')
    i = 0
    while i < len(lines):
        line = lines[i]

        # Skip comments and empty lines when not in a statement
        if not current and (line.strip().startswith('--') or not line.strip()):
            i += 1
            continue

        # Check for dollar quotes
        if not in_dollar_quote:
            # Look for start of dollar quote
            match = re.search(r'\$([_a-zA-Z]*)\$', line)
            if match:
                in_dollar_quote = True
                dollar_tag = match.group(0)
        else:
            # Look for end of dollar quote
            if dollar_tag in line:
                in_dollar_quote = False
                dollar_tag = None

        current.append(line)

        # If we're not in a dollar quote and the line ends with semicolon, it's the end of statement
        if not in_dollar_quote and line.rstrip().endswith(';'):
            stmt = '\n'.join(current).strip()
            if stmt and not stmt.startswith('--'):
                statements.append(stmt)
            current = []

        i += 1

    # Add any remaining statement
    if current:
        stmt = '\n'.join(current).strip()
        if stmt and not stmt.startswith('--'):
            statements.append(stmt)

    return statements

def load_dvdrental_to_neon():
    """Load the dvdrental database dump into Neon."""

    current_dir = Path(__file__).parent
    dvdrental_dir = current_dir / "dvdrental"
    restore_sql_path = dvdrental_dir / "restore.sql"

    if not restore_sql_path.exists():
        raise FileNotFoundError(f"restore.sql not found at {restore_sql_path}")

    print("Reading restore.sql file...")
    with open(restore_sql_path, 'r', encoding='utf-8') as f:
        sql_content = f.read()

    # Replace $$PATH$$ with the actual path FIRST before any other processing
    sql_content = sql_content.replace('$$PATH$$', str(dvdrental_dir.absolute()))

    # Clean up the SQL
    # Remove DROP/CREATE DATABASE
    sql_content = re.sub(r'DROP DATABASE[^;]*;', '', sql_content, flags=re.IGNORECASE)
    sql_content = re.sub(r'CREATE DATABASE[^;]*;', '', sql_content, flags=re.IGNORECASE)
    sql_content = re.sub(r'ALTER DATABASE[^;]*;', '', sql_content, flags=re.IGNORECASE)

    # Remove \connect
    sql_content = re.sub(r'\\connect[^\n]*\n', '', sql_content)

    # Remove SET default_with_oids
    sql_content = re.sub(r'SET default_with_oids[^;]*;', '', sql_content, flags=re.IGNORECASE)

    # Remove ALTER OWNER
    sql_content = re.sub(r'ALTER\s+(TABLE|SEQUENCE|VIEW|FUNCTION|AGGREGATE|TYPE|DOMAIN)[^;]+OWNER TO postgres;', '',
                        sql_content, flags=re.IGNORECASE | re.MULTILINE)

    print("Connecting to Neon database...")
    conn = psycopg2.connect(NEON_CONNECTION_STRING)
    conn.autocommit = True  # Use autocommit to avoid transaction abort issues
    cursor = conn.cursor()

    try:
        print("Parsing SQL statements...")
        statements = split_sql_statements(sql_content)

        print(f"Found {len(statements)} SQL statements")
        print("Executing statements...\n")

        copy_from_file_pattern = re.compile(r"COPY\s+(\S+)\s+\(([^)]+)\)\s+FROM\s+'([^']+)';", re.IGNORECASE)
        copy_from_stdin_pattern = re.compile(r"COPY\s+(\S+)\s+\(([^)]+)\)\s+FROM\s+stdin;", re.IGNORECASE)

        executed = 0
        skipped = 0
        errors = 0
        failed_copy_stmts = []

        i = 0
        while i < len(statements):
            stmt = statements[i]
            i += 1

            try:
                # Skip backslash-dot (end of COPY marker)
                if stmt.strip() == r'\.':
                    continue

                # Check if this is a COPY FROM 'file' statement
                copy_file_match = copy_from_file_pattern.match(stmt.strip())

                if copy_file_match:
                    table_name = copy_file_match.group(1)
                    columns = copy_file_match.group(2)
                    file_path = Path(copy_file_match.group(3))

                    if not file_path.exists():
                        print(f"⚠ [{i}/{len(statements)}] Skipping COPY for {table_name}: file not found")
                        skipped += 1
                        continue

                    # Execute COPY using copy_expert with STDIN
                    print(f"[{i}/{len(statements)}] Loading data into {table_name}...")

                    copy_stmt = f"COPY {table_name} ({columns}) FROM STDIN"

                    try:
                        with open(file_path, 'r', encoding='utf-8') as f:
                            cursor.copy_expert(copy_stmt, f)
                        executed += 1
                    except psycopg2.Error as fk_error:
                        # If it's a foreign key error, save for retry later
                        if 'foreign key constraint' in str(fk_error).lower():
                            print(f"  → Deferring due to FK constraint, will retry...")
                            failed_copy_stmts.append((table_name, columns, file_path, copy_stmt))
                            skipped += 1
                        else:
                            raise
                    continue

                # Check if this is a COPY FROM stdin statement
                copy_stdin_match = copy_from_stdin_pattern.match(stmt.strip())

                if copy_stdin_match:
                    # These are followed by inline data, skip them (we use the file-based COPY above)
                    skipped += 1
                    continue

                # Regular statement
                if any(keyword in stmt.upper() for keyword in ['CREATE TABLE', 'CREATE VIEW', 'CREATE SEQUENCE',
                                                                 'CREATE TYPE', 'CREATE FUNCTION', 'CREATE INDEX',
                                                                 'CREATE AGGREGATE', 'CREATE TRIGGER', 'ALTER TABLE',
                                                                 'CREATE DOMAIN']):
                    # Extract object name for better logging
                    match = re.search(r'CREATE\s+(TABLE|VIEW|SEQUENCE|TYPE|FUNCTION|INDEX|AGGREGATE|DOMAIN|TRIGGER)\s+(\S+)',
                                     stmt, re.IGNORECASE)
                    if match:
                        print(f"[{i}/{len(statements)}] Creating {match.group(1).upper()}: {match.group(2)}")

                cursor.execute(stmt)
                executed += 1

                # Show progress
                if i % 50 == 0:
                    print(f"  Progress: {i}/{len(statements)} statements processed")

            except psycopg2.Error as e:
                # Skip some expected errors
                error_msg = str(e)
                if 'already exists' in error_msg:
                    skipped += 1
                else:
                    print(f"⚠ Error in statement {i}: {e}")
                    print(f"  Statement preview: {stmt[:100]}...")
                    errors += 1
                    # Continue loading (autocommit means no rollback needed)

        # Retry failed COPY statements
        if failed_copy_stmts:
            print(f"\nRetrying {len(failed_copy_stmts)} deferred COPY statements...")
            max_retries = 3
            for retry_num in range(max_retries):
                if not failed_copy_stmts:
                    break

                print(f"  Retry attempt {retry_num + 1}/{max_retries}...")
                still_failing = []

                for table_name, columns, file_path, copy_stmt in failed_copy_stmts:
                    try:
                        print(f"  → Retrying {table_name}...")
                        with open(file_path, 'r', encoding='utf-8') as f:
                            cursor.copy_expert(copy_stmt, f)
                        executed += 1
                        print(f"    ✓ Success!")
                    except psycopg2.Error as e:
                        if 'foreign key constraint' in str(e).lower():
                            still_failing.append((table_name, columns, file_path, copy_stmt))
                        else:
                            print(f"    ✗ Error: {e}")
                            errors += 1

                failed_copy_stmts = still_failing

            if failed_copy_stmts:
                print(f"\n⚠ Warning: {len(failed_copy_stmts)} tables still have FK errors:")
                for table_name, _, _, _ in failed_copy_stmts:
                    print(f"  - {table_name}")
                errors += len(failed_copy_stmts)

        print("\n" + "="*60)
        print(f"Execution Summary:")
        print(f"  Statements executed: {executed}")
        print(f"  Statements skipped:  {skipped}")
        print(f"  Errors encountered:  {errors}")
        print("="*60)

        # Print statistics
        print("\nDatabase Statistics:")
        print("="*60)

        tables_to_check = [
            'actor', 'film', 'customer', 'rental',
            'payment', 'inventory', 'category', 'language',
            'address', 'city', 'country', 'staff', 'store',
            'film_actor', 'film_category'
        ]

        for table in tables_to_check:
            try:
                cursor.execute(f"SELECT COUNT(*) FROM public.{table}")
                count = cursor.fetchone()[0]
                if count > 0:
                    print(f"  {table:20s}: {count:6,d} records")
            except psycopg2.Error:
                pass

        print("="*60)

        print("\n✓ Database load completed!")

    except Exception as e:
        print(f"\n✗ Fatal error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
    finally:
        cursor.close()
        conn.close()
        print("\nDatabase connection closed.")

if __name__ == "__main__":
    try:
        load_dvdrental_to_neon()
    except Exception as e:
        print(f"\nFailed: {e}")
        sys.exit(1)
