from sqlalchemy.orm import Session
from app.db.database import SessionLocal, engine
from app.models.user import User, UserRole, Gender
from app.models.hostel import Hostel, Room, Review, InteractionLog, Report, VerificationRequest, Favorite
from app.core.security import get_password_hash

def init_db() -> None:
    """Initialize database with tables and initial data"""
    # Create all tables
    from app.db.database import Base
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    # Check if admin user already exists
    admin_user = db.query(User).filter(User.email == "admin@hostelfinder.com").first()
    if not admin_user:
        # Create admin user
        admin_user = User(
            name="Admin User",
            email="admin@hostelfinder.com",
            password_hash=get_password_hash("admin123"),
            gender=Gender.OTHER,
            role=UserRole.ADMIN,
            phone="+1234567890"
        )
        db.add(admin_user)
        db.commit()
        print("✅ Admin user created")
    
    # Check if demo owner exists
    owner_user = db.query(User).filter(User.email == "owner@hostelfinder.com").first()
    if not owner_user:
        # Create demo owner
        owner_user = User(
            name="Demo Owner",
            email="owner@hostelfinder.com",
            password_hash=get_password_hash("owner123"),
            gender=Gender.MALE,
            role=UserRole.OWNER,
            phone="+1234567891"
        )
        db.add(owner_user)
        db.commit()
        print("✅ Demo owner created")
    
    # Check if demo student exists
    student_user = db.query(User).filter(User.email == "student@hostelfinder.com").first()
    if not student_user:
        # Create demo student
        student_user = User(
            name="Demo Student",
            email="student@hostelfinder.com",
            password_hash=get_password_hash("student123"),
            gender=Gender.FEMALE,
            role=UserRole.STUDENT,
            phone="+1234567892"
        )
        db.add(student_user)
        db.commit()
        print("✅ Demo student created")
    
    # Check if demo hostel exists
    demo_hostel = db.query(Hostel).filter(Hostel.name == "Demo Hostel").first()
    if not demo_hostel:
        # Create demo hostel
        demo_hostel = Hostel(
            owner_id=owner_user.id,
            name="Demo Hostel",
            address="123 University Street, College Town",
            description="A modern hostel with excellent facilities for students",
            video_url="https://example.com/video.mp4",
            verified=True
        )
        db.add(demo_hostel)
        db.commit()
        print("✅ Demo hostel created")
        
        # Create demo rooms
        rooms_data = [
            {"capacity": 2, "beds_available": 2, "rent": 5000, "facilities": "AC, WiFi, Study Table"},
            {"capacity": 3, "beds_available": 3, "rent": 4000, "facilities": "WiFi, Study Table"},
            {"capacity": 1, "beds_available": 1, "rent": 7000, "facilities": "AC, WiFi, Private Bathroom"},
        ]
        
        for room_data in rooms_data:
            room = Room(
                hostel_id=demo_hostel.id,
                **room_data
            )
            db.add(room)
        
        db.commit()
        print("✅ Demo rooms created")
    
    db.close()
    print("🎉 Database initialization completed!")

if __name__ == "__main__":
    init_db()
