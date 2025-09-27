from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, ForeignKey, Float
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.db.database import Base

class Hostel(Base):
    __tablename__ = "hostels"
    
    id = Column(Integer, primary_key=True, index=True)
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    name = Column(String(255), nullable=False)
    address = Column(Text, nullable=False)
    description = Column(Text)
    video_url = Column(String(500), nullable=True)
    verified = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    owner = relationship("User", back_populates="owned_hostels")
    rooms = relationship("Room", back_populates="hostel")
    reviews = relationship("Review", back_populates="hostel")
    interaction_logs = relationship("InteractionLog", back_populates="hostel")
    reports = relationship("Report", back_populates="hostel")
    favorites = relationship("Favorite", back_populates="hostel")
    verification_requests = relationship("VerificationRequest", back_populates="hostel")

class Room(Base):
    __tablename__ = "rooms"
    
    id = Column(Integer, primary_key=True, index=True)
    hostel_id = Column(Integer, ForeignKey("hostels.id"), nullable=False)
    capacity = Column(Integer, nullable=False)
    beds_available = Column(Integer, nullable=False)
    rent = Column(Integer, nullable=False)  # Monthly rent
    facilities = Column(Text, nullable=True)  # JSON string of facilities
    
    # Relationships
    hostel = relationship("Hostel", back_populates="rooms")

class Review(Base):
    __tablename__ = "reviews"
    
    id = Column(Integer, primary_key=True, index=True)
    hostel_id = Column(Integer, ForeignKey("hostels.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    rating = Column(Integer, nullable=False)  # 1-5 stars
    comment = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    hostel = relationship("Hostel", back_populates="reviews")
    user = relationship("User", back_populates="reviews")

class InteractionLog(Base):
    __tablename__ = "interaction_log"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    hostel_id = Column(Integer, ForeignKey("hostels.id"), nullable=False)
    type = Column(String(50), nullable=False)  # whatsapp, call, visit, etc.
    safety_confirmed = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    user = relationship("User", back_populates="interaction_logs")
    hostel = relationship("Hostel", back_populates="interaction_logs")

class Report(Base):
    __tablename__ = "reports"
    
    id = Column(Integer, primary_key=True, index=True)
    hostel_id = Column(Integer, ForeignKey("hostels.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    reason = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    hostel = relationship("Hostel", back_populates="reports")
    user = relationship("User", back_populates="reports")

class VerificationRequest(Base):
    __tablename__ = "verification_requests"
    
    id = Column(Integer, primary_key=True, index=True)
    hostel_id = Column(Integer, ForeignKey("hostels.id"), nullable=False)
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    status = Column(String(20), default="pending")  # pending, approved, rejected
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    hostel = relationship("Hostel", back_populates="verification_requests")
    owner = relationship("User", back_populates="verification_requests")

class Favorite(Base):
    __tablename__ = "favorites"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    hostel_id = Column(Integer, ForeignKey("hostels.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    user = relationship("User", back_populates="favorites")
    hostel = relationship("Hostel", back_populates="favorites")
