from typing import Any, Dict, Optional, Union, List
from sqlalchemy.orm import Session
from app import models, schemas
from app.crud.base import CRUDBase

class CRUDHostel(CRUDBase[models.Hostel, schemas.HostelCreate, schemas.HostelUpdate]):
    def get_multi_by_owner(
        self, db: Session, *, owner_id: int, skip: int = 0, limit: int = 100
    ) -> List[models.Hostel]:
        return (
            db.query(self.model)
            .filter(models.Hostel.owner_id == owner_id)
            .offset(skip)
            .limit(limit)
            .all()
        )
    
    def get_verified_hostels(
        self, db: Session, *, skip: int = 0, limit: int = 100
    ) -> List[models.Hostel]:
        return (
            db.query(self.model)
            .filter(models.Hostel.verified == True)
            .offset(skip)
            .limit(limit)
            .all()
        )

class CRUDRoom(CRUDBase[models.Room, schemas.RoomCreate, schemas.RoomUpdate]):
    def get_multi_by_hostel(
        self, db: Session, *, hostel_id: int, skip: int = 0, limit: int = 100
    ) -> List[models.Room]:
        return (
            db.query(self.model)
            .filter(models.Room.hostel_id == hostel_id)
            .offset(skip)
            .limit(limit)
            .all()
        )

class CRUDReview(CRUDBase[models.Review, schemas.ReviewCreate, schemas.ReviewUpdate]):
    def get_multi_by_hostel(
        self, db: Session, *, hostel_id: int, skip: int = 0, limit: int = 100
    ) -> List[models.Review]:
        return (
            db.query(self.model)
            .filter(models.Review.hostel_id == hostel_id)
            .offset(skip)
            .limit(limit)
            .all()
        )
    
    def get_multi_by_user(
        self, db: Session, *, user_id: int, skip: int = 0, limit: int = 100
    ) -> List[models.Review]:
        return (
            db.query(self.model)
            .filter(models.Review.user_id == user_id)
            .offset(skip)
            .limit(limit)
            .all()
        )

class CRUDInteractionLog(CRUDBase[models.InteractionLog, schemas.InteractionLogCreate, schemas.InteractionLogUpdate]):
    def get_multi_by_user(
        self, db: Session, *, user_id: int, skip: int = 0, limit: int = 100
    ) -> List[models.InteractionLog]:
        return (
            db.query(self.model)
            .filter(models.InteractionLog.user_id == user_id)
            .offset(skip)
            .limit(limit)
            .all()
        )
    
    def get_multi_by_hostel(
        self, db: Session, *, hostel_id: int, skip: int = 0, limit: int = 100
    ) -> List[models.InteractionLog]:
        return (
            db.query(self.model)
            .filter(models.InteractionLog.hostel_id == hostel_id)
            .offset(skip)
            .limit(limit)
            .all()
        )

class CRUDReport(CRUDBase[models.Report, schemas.ReportCreate, schemas.ReportUpdate]):
    def get_multi_by_hostel(
        self, db: Session, *, hostel_id: int, skip: int = 0, limit: int = 100
    ) -> List[models.Report]:
        return (
            db.query(self.model)
            .filter(models.Report.hostel_id == hostel_id)
            .offset(skip)
            .limit(limit)
            .all()
        )
    
    def get_multi_by_user(
        self, db: Session, *, user_id: int, skip: int = 0, limit: int = 100
    ) -> List[models.Report]:
        return (
            db.query(self.model)
            .filter(models.Report.user_id == user_id)
            .offset(skip)
            .limit(limit)
            .all()
        )

class CRUDVerificationRequest(CRUDBase[models.VerificationRequest, schemas.VerificationRequestCreate, schemas.VerificationRequestUpdate]):
    def get_multi_by_owner(
        self, db: Session, *, owner_id: int, skip: int = 0, limit: int = 100
    ) -> List[models.VerificationRequest]:
        return (
            db.query(self.model)
            .filter(models.VerificationRequest.owner_id == owner_id)
            .offset(skip)
            .limit(limit)
            .all()
        )
    
    def get_pending_requests(
        self, db: Session, *, skip: int = 0, limit: int = 100
    ) -> List[models.VerificationRequest]:
        return (
            db.query(self.model)
            .filter(models.VerificationRequest.status == "pending")
            .offset(skip)
            .limit(limit)
            .all()
        )

class CRUDFavorite(CRUDBase[models.Favorite, schemas.FavoriteCreate, schemas.FavoriteUpdate]):
    def get_multi_by_user(
        self, db: Session, *, user_id: int, skip: int = 0, limit: int = 100
    ) -> List[models.Favorite]:
        return (
            db.query(self.model)
            .filter(models.Favorite.user_id == user_id)
            .offset(skip)
            .limit(limit)
            .all()
        )
    
    def get_by_user_and_hostel(
        self, db: Session, *, user_id: int, hostel_id: int
    ) -> Optional[models.Favorite]:
        return (
            db.query(self.model)
            .filter(
                models.Favorite.user_id == user_id,
                models.Favorite.hostel_id == hostel_id
            )
            .first()
        )

hostel = CRUDHostel(models.Hostel)
room = CRUDRoom(models.Room)
review = CRUDReview(models.Review)
interaction_log = CRUDInteractionLog(models.InteractionLog)
report = CRUDReport(models.Report)
verification_request = CRUDVerificationRequest(models.VerificationRequest)
favorite = CRUDFavorite(models.Favorite)
