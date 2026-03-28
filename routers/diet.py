from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import Meal, User
from schemas import MealCreate, MealResponse
from fitauth import get_current_user
from typing import List
import datetime

router = APIRouter(prefix="/diet", tags=["Diet"])

# GET all meals for current user
@router.get("/", response_model=List[MealResponse])
def get_meals(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return db.query(Meal).filter(Meal.user_id == current_user.id).all()

# GET today's meals
@router.get("/today", response_model=List[MealResponse])
def get_today_meals(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    today = datetime.date.today()
    return db.query(Meal).filter(Meal.user_id == current_user.id, Meal.date == today).all()

# GET meals by date
@router.get("/date/{date}", response_model=List[MealResponse])
def get_meals_by_date(date: datetime.date, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return db.query(Meal).filter(Meal.user_id == current_user.id, Meal.date == date).all()

# POST add meal
@router.post("/", response_model=MealResponse)
def add_meal(data: MealCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    meal = Meal(**data.dict(), user_id=current_user.id)
    db.add(meal)
    db.commit()
    db.refresh(meal)
    return meal

# DELETE meal
@router.delete("/{id}")
def delete_meal(id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    meal = db.query(Meal).filter(Meal.id == id, Meal.user_id == current_user.id).first()
    if not meal:
        raise HTTPException(status_code=404, detail="Meal not found")
    db.delete(meal)
    db.commit()
    return {"message": "Meal deleted successfully"}