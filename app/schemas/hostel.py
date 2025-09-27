from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class HostelBase(BaseModel):
    name: str
    address: str
    description: Optional[str] = None
    video_url: Optional[str] = None

class HostelCreate(HostelBase):
    owner_id: Optional[int] = None  # Optional for owners (auto-set), required for admins

class HostelUpdate(BaseModel):
    name: Optional[str] = None
    address: Optional[str] = None
    description: Optional[str] = None
    video_url: Optional[str] = None
    verified: Optional[bool] = None

class HostelInDB(HostelBase):
    id: int
    owner_id: int
    verified: bool
    created_at: datetime

    class Config:
        from_attributes = True

class Hostel(HostelInDB):
    pass

class RoomBase(BaseModel):
    capacity: int
    beds_available: int
    rent: int
    facilities: Optional[str] = None

class RoomCreate(RoomBase):
    pass  # hostel_id will be set from URL parameter

class RoomUpdate(BaseModel):
    capacity: Optional[int] = None
    beds_available: Optional[int] = None
    rent: Optional[int] = None
    facilities: Optional[str] = None

class RoomInDB(RoomBase):
    id: int
    hostel_id: int

    class Config:
        from_attributes = True

class Room(RoomInDB):
    pass

class ReviewBase(BaseModel):
    rating: int
    comment: Optional[str] = None

class ReviewCreate(ReviewBase):
    pass  # hostel_id will be set from URL parameter

class ReviewUpdate(BaseModel):
    rating: Optional[int] = None
    comment: Optional[str] = None

class ReviewInDB(ReviewBase):
    id: int
    hostel_id: int
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class Review(ReviewInDB):
    pass

class InteractionLogBase(BaseModel):
    type: str
    safety_confirmed: bool = False

class InteractionLogCreate(InteractionLogBase):
    hostel_id: int

class InteractionLogUpdate(BaseModel):
    type: Optional[str] = None
    safety_confirmed: Optional[bool] = None

class InteractionLogInDB(InteractionLogBase):
    id: int
    user_id: int
    hostel_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class InteractionLog(InteractionLogInDB):
    pass

class ReportBase(BaseModel):
    reason: str

class ReportCreate(ReportBase):
    hostel_id: int

class ReportUpdate(BaseModel):
    reason: Optional[str] = None

class ReportInDB(ReportBase):
    id: int
    hostel_id: int
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class Report(ReportInDB):
    pass

class VerificationRequestBase(BaseModel):
    status: str = "pending"

class VerificationRequestCreate(VerificationRequestBase):
    hostel_id: int

class VerificationRequestUpdate(BaseModel):
    status: Optional[str] = None

class VerificationRequestInDB(VerificationRequestBase):
    id: int
    hostel_id: int
    owner_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class VerificationRequest(VerificationRequestInDB):
    pass

class FavoriteBase(BaseModel):
    pass

class FavoriteCreate(FavoriteBase):
    hostel_id: int

class FavoriteUpdate(BaseModel):
    pass

class FavoriteInDB(FavoriteBase):
    id: int
    user_id: int
    hostel_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class Favorite(FavoriteInDB):
    pass
