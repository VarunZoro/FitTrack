from pydantic import BaseModel
from datetime import date
from typing import Optional, List

# ── User Schemas ──
class UserCreate(BaseModel):
    username: str
    password: str
    role: Optional[str] = "member"
    full_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    sub_expiry: Optional[date] = None
    sub_fee: Optional[float] = None

class UserResponse(BaseModel):
    id: int
    username: str
    role: str
    full_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    joined_date: Optional[date] = None
    sub_expiry: Optional[date] = None
    sub_fee: Optional[float] = None
    is_active: bool

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

# ── Exercise Schemas ──
class ExerciseCreate(BaseModel):
    name: str
    sets: int
    reps: int
    weight: Optional[float] = None
    notes: Optional[str] = None

class ExerciseResponse(ExerciseCreate):
    id: int
    workout_id: int

    class Config:
        from_attributes = True

# ── Workout Schemas ──
class WorkoutCreate(BaseModel):
    name: str
    date: date
    notes: Optional[str] = None
    exercises: Optional[List[ExerciseCreate]] = []

class WorkoutResponse(BaseModel):
    id: int
    user_id: int
    name: str
    date: date
    notes: Optional[str] = None
    exercises: List[ExerciseResponse] = []

    class Config:
        from_attributes = True

# ── Meal Schemas ──
class MealCreate(BaseModel):
    name: str
    date: date
    calories: float
    protein: float
    carbs: float
    fats: float
    notes: Optional[str] = None

class MealResponse(MealCreate):
    id: int
    user_id: int

    class Config:
        from_attributes = True

# ── BodyLog Schemas ──
class BodyLogCreate(BaseModel):
    date: date
    weight: Optional[float] = None
    chest: Optional[float] = None
    waist: Optional[float] = None
    hips: Optional[float] = None
    arms: Optional[float] = None
    notes: Optional[str] = None

class BodyLogResponse(BodyLogCreate):
    id: int
    user_id: int

    class Config:
        from_attributes = True