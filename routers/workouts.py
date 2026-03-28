from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import Workout, Exercise, User
from schemas import WorkoutCreate, WorkoutResponse
from fitauth import get_current_user
from typing import List

router = APIRouter(prefix="/workouts", tags=["Workouts"])

# GET all workouts for current user
@router.get("/", response_model=List[WorkoutResponse])
def get_workouts(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return db.query(Workout).filter(Workout.user_id == current_user.id).all()

# GET single workout
@router.get("/{id}", response_model=WorkoutResponse)
def get_workout(id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    w = db.query(Workout).filter(Workout.id == id, Workout.user_id == current_user.id).first()
    if not w:
        raise HTTPException(status_code=404, detail="Workout not found")
    return w

# POST create workout with exercises
@router.post("/", response_model=WorkoutResponse)
def create_workout(data: WorkoutCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    workout = Workout(
        user_id=current_user.id,
        name=data.name,
        date=data.date,
        notes=data.notes
    )
    db.add(workout)
    db.commit()
    db.refresh(workout)
    for ex in data.exercises:
        exercise = Exercise(
            workout_id=workout.id,
            name=ex.name,
            sets=ex.sets,
            reps=ex.reps,
            weight=ex.weight,
            notes=ex.notes
        )
        db.add(exercise)
    db.commit()
    db.refresh(workout)
    return workout

# DELETE workout
@router.delete("/{id}")
def delete_workout(id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    w = db.query(Workout).filter(Workout.id == id, Workout.user_id == current_user.id).first()
    if not w:
        raise HTTPException(status_code=404, detail="Workout not found")
    db.delete(w)
    db.commit()
    return {"message": "Workout deleted successfully"}

# ADD exercise to existing workout
@router.post("/{id}/exercises")
def add_exercise(id: int, data: dict, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    w = db.query(Workout).filter(Workout.id == id, Workout.user_id == current_user.id).first()
    if not w:
        raise HTTPException(status_code=404, detail="Workout not found")
    exercise = Exercise(
        workout_id=id,
        name=data.get("name"),
        sets=data.get("sets"),
        reps=data.get("reps"),
        weight=data.get("weight"),
        notes=data.get("notes")
    )
    db.add(exercise)
    db.commit()
    return {"message": "Exercise added"}