#!/usr/bin/env python3
"""
Test script to verify database setup and models
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.db.init_db import init_db
from app.db.database import SessionLocal
from app.models.user import User, UserRole, Gender
from app.models.hostel import Hostel, Room, Review, InteractionLog, Report, VerificationRequest, Favorite
from app.crud import user, hostel, room, review, interaction_log, report, verification_request, favorite

def test_database_connection():
    """Test database connection"""
    try:
        db = SessionLocal()
        # Test basic query
        user_count = db.query(User).count()
        print(f"✅ Database connection successful! Found {user_count} users.")
        db.close()
        return True
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        return False

def test_models():
    """Test model creation and relationships"""
    try:
        db = SessionLocal()
        
        # Test User model
        users = db.query(User).all()
        print(f"✅ User model: Found {len(users)} users")
        
        # Test Hostel model
        hostels = db.query(Hostel).all()
        print(f"✅ Hostel model: Found {len(hostels)} hostels")
        
        # Test Room model
        rooms = db.query(Room).all()
        print(f"✅ Room model: Found {len(rooms)} rooms")
        
        # Test Review model
        reviews = db.query(Review).all()
        print(f"✅ Review model: Found {len(reviews)} reviews")
        
        # Test other models
        interaction_logs = db.query(InteractionLog).all()
        reports = db.query(Report).all()
        verification_requests = db.query(VerificationRequest).all()
        favorites = db.query(Favorite).all()
        
        print(f"✅ InteractionLog model: Found {len(interaction_logs)} logs")
        print(f"✅ Report model: Found {len(reports)} reports")
        print(f"✅ VerificationRequest model: Found {len(verification_requests)} requests")
        print(f"✅ Favorite model: Found {len(favorites)} favorites")
        
        db.close()
        return True
    except Exception as e:
        print(f"❌ Model test failed: {e}")
        return False

def test_crud_operations():
    """Test CRUD operations"""
    try:
        db = SessionLocal()
        
        # Test user CRUD
        test_user = user.get_by_email(db, email="admin@hostelfinder.com")
        if test_user:
            print(f"✅ User CRUD: Found admin user - {test_user.name}")
        
        # Test hostel CRUD
        hostels = hostel.get_verified_hostels(db)
        print(f"✅ Hostel CRUD: Found {len(hostels)} verified hostels")
        
        # Test room CRUD
        if hostels:
            rooms = room.get_multi_by_hostel(db, hostel_id=hostels[0].id)
            print(f"✅ Room CRUD: Found {len(rooms)} rooms for first hostel")
        
        db.close()
        return True
    except Exception as e:
        print(f"❌ CRUD test failed: {e}")
        return False

def main():
    """Main test function"""
    print("🚀 Testing Hostel Finder Database Setup...")
    print("=" * 50)
    
    # Initialize database
    print("📊 Initializing database...")
    init_db()
    
    # Test connection
    print("\n🔌 Testing database connection...")
    if not test_database_connection():
        return False
    
    # Test models
    print("\n📋 Testing models...")
    if not test_models():
        return False
    
    # Test CRUD operations
    print("\n🔧 Testing CRUD operations...")
    if not test_crud_operations():
        return False
    
    print("\n🎉 All tests passed! Database is ready for Hostel Finder MVP!")
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
