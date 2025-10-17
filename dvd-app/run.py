#!/usr/bin/env python3
"""Script to run the DVD Rental application."""
import os
import sys

# Add the current directory to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import app

if __name__ == '__main__':
    print("=" * 60)
    print("DVD Rental Database Viewer")
    print("=" * 60)
    print("\nStarting server...")
    print("Open your browser and navigate to: http://localhost:5050")
    print("Press Ctrl+C to stop the server\n")
    print("=" * 60)

    app.run(debug=True, port=5050, host='0.0.0.0')
