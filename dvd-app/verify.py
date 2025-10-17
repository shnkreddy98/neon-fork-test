#!/usr/bin/env python3
"""Quick verification script to test the application."""
import sys
from db import get_connection
from models import Film, Actor, Customer, Category, Rental, Store

def test_connection():
    """Test database connection."""
    print("Testing database connection...", end=" ")
    try:
        conn = get_connection()
        conn.close()
        print("✓ Connected")
        return True
    except Exception as e:
        print(f"✗ Failed: {e}")
        return False

def test_models():
    """Test data models."""
    tests = [
        ("Films", lambda: Film.get_all(limit=5)),
        ("Actors", lambda: Actor.get_all(limit=5)),
        ("Customers", lambda: Customer.get_all(limit=5)),
        ("Categories", lambda: Category.get_all()),
        ("Rentals", lambda: Rental.get_recent(limit=5)),
        ("Stores", lambda: Store.get_all()),
    ]

    print("\nTesting data models:")
    all_passed = True
    for name, func in tests:
        print(f"  {name}...", end=" ")
        try:
            data = func()
            if isinstance(data, list) and len(data) > 0:
                print(f"✓ ({len(data)} records)")
            else:
                print(f"✓ (0 records)")
        except Exception as e:
            print(f"✗ Failed: {e}")
            all_passed = False

    return all_passed

def main():
    """Run all verification tests."""
    print("=" * 60)
    print("DVD Rental Application - Verification")
    print("=" * 60)

    if not test_connection():
        print("\n✗ Database connection failed. Please check your .env file.")
        sys.exit(1)

    if not test_models():
        print("\n✗ Some model tests failed.")
        sys.exit(1)

    print("\n" + "=" * 60)
    print("✓ All verification tests passed!")
    print("=" * 60)
    print("\nYou can now run the application with:")
    print("  uv run python run.py")
    print("\nOr run tests with:")
    print("  uv run pytest -v --ignore=test_e2e.py")
    print("=" * 60)

if __name__ == '__main__':
    main()
