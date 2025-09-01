#!/usr/bin/env python3
"""
Simple test script to verify the Flask application can start without errors.
"""

import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from app import app, db, User
    
    print("✓ All imports successful")
    
    # Test database creation
    with app.app_context():
        try:
            db.create_all()
            print("✓ Database tables created successfully")
            
            # Test if we can query the database
            user_count = User.query.count()
            print(f"✓ Database connection successful (users: {user_count})")
            
        except Exception as e:
            if "no such column" in str(e):
                print("⚠️  Database schema mismatch detected!")
                print("   The database structure doesn't match the current models.")
                print("\n   To fix this, run the migration script:")
                print("   python migrate_db.py")
                print("\n   Or manually reset the database by deleting:")
                print("   instance/users.db")
                print("\n   Then restart the application.")
            else:
                print(f"✗ Database error: {e}")
            sys.exit(1)
    
    print("✓ Application is ready to run!")
    print("\nTo start the application, run:")
    print("python app.py")
    
except ImportError as e:
    print(f"✗ Import error: {e}")
    print("Make sure all dependencies are installed:")
    print("pip install -r requirements.txt")
    
except Exception as e:
    print(f"✗ Error: {e}")
    print("Check the application code for issues")

if __name__ == "__main__":
    print("Testing WeatherGuard Harvest application...")
