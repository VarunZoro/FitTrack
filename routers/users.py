from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import User
from schemas import UserCreate, UserResponse, Token
from fitauth import hash_password, verify_password, create_access_token, get_current_user, require_admin
from typing import List

router = APIRouter(prefix="/users", tags=["Users"])

# Register (admin only can create members)
@router.post("/register", response_model=UserResponse)
def register(data: UserCreate, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.username == data.username).first()
    if existing:
        raise HTTPException(status_code=400, detail="Username already taken")
    user = User(
        username=data.username,
        password=hash_password(data.password),
        role=data.role,
        full_name=data.full_name,
        email=data.email,
        phone=data.phone,
        sub_expiry=data.sub_expiry,
        sub_fee=data.sub_fee,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

# Login
@router.post("/login", response_model=Token)
def login(data: UserCreate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == data.username).first()
    if not user or not verify_password(data.password, user.password):
        raise HTTPException(status_code=401, detail="Invalid username or password")
    token = create_access_token({"user_id": user.id})
    return {"access_token": token, "token_type": "bearer"}

# Get current user profile
@router.get("/me", response_model=UserResponse)
def get_me(current_user: User = Depends(get_current_user)):
    return current_user

# Get all members (admin only)
@router.get("/", response_model=List[UserResponse])
def get_all_members(db: Session = Depends(get_db), admin: User = Depends(require_admin)):
    return db.query(User).filter(User.role == "member").all()

# Update member (admin only)
@router.put("/{id}", response_model=UserResponse)
def update_member(id: int, data: UserCreate, db: Session = Depends(get_db), admin: User = Depends(require_admin)):
    user = db.query(User).filter(User.id == id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Member not found")
    user.full_name  = data.full_name
    user.email      = data.email
    user.phone      = data.phone
    user.sub_expiry = data.sub_expiry
    user.sub_fee    = data.sub_fee
    db.commit()
    db.refresh(user)
    return user

# Delete member (admin only)
@router.delete("/{id}")
def delete_member(id: int, db: Session = Depends(get_db), admin: User = Depends(require_admin)):
    user = db.query(User).filter(User.id == id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Member not found")
    db.delete(user)
    db.commit()
    return {"message": "Member deleted successfully"}