from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.api import deps
from app.db.database import get_db

router = APIRouter()

@router.get("/", response_model=List[schemas.Hostel])
def read_hostels(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """
    Retrieve hostels (only verified hostels for students).
    """
    hostels = crud.hostel.get_verified_hostels(db, skip=skip, limit=limit)
    return hostels

@router.post("/", response_model=schemas.Hostel)
def create_hostel(
    *,
    db: Session = Depends(get_db),
    hostel_in: schemas.HostelCreate,
    current_user: models.User = Depends(deps.get_current_owner_or_admin),
) -> Any:
    """
    🏨 **Create new hostel**
    
    **Permissions:**
    - **Owners**: Can create hostels for themselves (owner_id auto-set)
    - **Admins**: Can create hostels for any owner (must specify owner_id)
    
    **Usage:**
    - **For Owners**: Just provide hostel details, owner_id will be set automatically
    - **For Admins**: Provide hostel details + owner_id of the owner
    """
    # Determine the owner_id based on user role
    if crud.user.is_owner(current_user):
        # Owner creates hostel for themselves
        owner_id = current_user.id
    elif crud.user.is_admin(current_user):
        # Admin can create hostel for any owner
        if hostel_in.owner_id is None:
            raise HTTPException(status_code=400, detail="Admin must specify owner_id")
        owner_id = hostel_in.owner_id
    else:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    
    # Create hostel data with correct owner_id
    hostel_data = schemas.HostelCreate(
        name=hostel_in.name,
        address=hostel_in.address,
        description=hostel_in.description,
        video_url=hostel_in.video_url,
        owner_id=owner_id
    )
    
    hostel = crud.hostel.create(db, obj_in=hostel_data)
    return hostel

@router.get("/{hostel_id}", response_model=schemas.Hostel)
def read_hostel(
    *,
    db: Session = Depends(get_db),
    hostel_id: int,
) -> Any:
    """
    Get hostel by ID.
    """
    hostel = crud.hostel.get(db, id=hostel_id)
    if not hostel:
        raise HTTPException(status_code=404, detail="Hostel not found")
    return hostel

@router.put("/{hostel_id}", response_model=schemas.Hostel)
def update_hostel(
    *,
    db: Session = Depends(get_db),
    hostel_id: int,
    hostel_in: schemas.HostelUpdate,
    current_user: models.User = Depends(deps.get_current_owner_or_admin),
) -> Any:
    """
    Update a hostel (owner or admin only).
    """
    hostel = crud.hostel.get(db, id=hostel_id)
    if not hostel:
        raise HTTPException(status_code=404, detail="Hostel not found")
    
    # Check if user owns the hostel or is admin
    if crud.user.is_owner(current_user) and hostel.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not enough permissions to update this hostel")
    
    hostel = crud.hostel.update(db, db_obj=hostel, obj_in=hostel_in)
    return hostel

@router.delete("/{hostel_id}", response_model=schemas.Hostel)
def delete_hostel(
    *,
    db: Session = Depends(get_db),
    hostel_id: int,
    current_user: models.User = Depends(deps.get_current_owner_or_admin),
) -> Any:
    """
    Delete a hostel (owner or admin only).
    """
    hostel = crud.hostel.get(db, id=hostel_id)
    if not hostel:
        raise HTTPException(status_code=404, detail="Hostel not found")
    
    # Check if user owns the hostel or is admin
    if crud.user.is_owner(current_user) and hostel.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not enough permissions to delete this hostel")
    
    hostel = crud.hostel.remove(db, id=hostel_id)
    return hostel

# Room endpoints
@router.get("/{hostel_id}/rooms", response_model=List[schemas.Room])
def read_rooms(
    *,
    db: Session = Depends(get_db),
    hostel_id: int,
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """
    Retrieve rooms for a specific hostel.
    """
    rooms = crud.room.get_multi_by_hostel(db, hostel_id=hostel_id, skip=skip, limit=limit)
    return rooms

@router.post("/{hostel_id}/rooms", response_model=schemas.Room)
def create_room(
    *,
    db: Session = Depends(get_db),
    hostel_id: int,
    room_in: schemas.RoomCreate,
    current_user: models.User = Depends(deps.get_current_owner_or_admin),
) -> Any:
    """
    Create new room for a hostel (owner or admin only).
    """
    # Verify hostel exists and user has permission
    hostel = crud.hostel.get(db, id=hostel_id)
    if not hostel:
        raise HTTPException(status_code=404, detail="Hostel not found")
    
    if crud.user.is_owner(current_user) and hostel.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not enough permissions to add room to this hostel")
    
    # Create room instance directly
    room = models.Room(
        hostel_id=hostel_id,
        capacity=room_in.capacity,
        beds_available=room_in.beds_available,
        rent=room_in.rent,
        facilities=room_in.facilities
    )
    
    db.add(room)
    db.commit()
    db.refresh(room)
    return room
