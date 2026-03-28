from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from database import Base
import datetime

class User(Base):
    __tablename__ = "users"

    id           = Column(Integer, primary_key=True, index=True)
    username     = Column(String, unique=True, nullable=False)
    password     = Column(String, nullable=False)
    role         = Column(String, default="member")  # "admin" or "member"
    full_name    = Column(String, nullable=True)
    email        = Column(String, nullable=True)
    phone        = Column(String, nullable=True)
    joined_date  = Column(Date, default=datetime.date.today)
    sub_expiry   = Column(Date, nullable=True)
    sub_fee      = Column(Float, nullable=True)
    is_active    = Column(Boolean, default=True)

    workouts     = relationship("Workout",     back_populates="owner")
    meals        = relationship("Meal",        back_populates="owner")
    body_logs    = relationship("BodyLog",     back_populates="owner")

class Workout(Base):
    __tablename__ = "workouts"

    id         = Column(Integer, primary_key=True, index=True)
    user_id    = Column(Integer, ForeignKey("users.id"), nullable=False)
    name       = Column(String, nullable=False)   # e.g. "Push Day"
    date       = Column(Date, default=datetime.date.today)
    notes      = Column(String, nullable=True)

    owner      = relationship("User", back_populates="workouts")
    exercises  = relationship("Exercise", back_populates="workout")

class Exercise(Base):
    __tablename__ = "exercises"

    id         = Column(Integer, primary_key=True, index=True)
    workout_id = Column(Integer, ForeignKey("workouts.id"), nullable=False)
    name       = Column(String, nullable=False)
    sets       = Column(Integer, nullable=False)
    reps       = Column(Integer, nullable=False)
    weight     = Column(Float, nullable=True)   # in kg
    notes      = Column(String, nullable=True)

    workout    = relationship("Workout", back_populates="exercises")

class Meal(Base):
    __tablename__ = "meals"

    id         = Column(Integer, primary_key=True, index=True)
    user_id    = Column(Integer, ForeignKey("users.id"), nullable=False)
    name       = Column(String, nullable=False)   # e.g. "Breakfast"
    date       = Column(Date, default=datetime.date.today)
    calories   = Column(Float, nullable=False)
    protein    = Column(Float, nullable=False)
    carbs      = Column(Float, nullable=False)
    fats       = Column(Float, nullable=False)
    notes      = Column(String, nullable=True)

    owner      = relationship("User", back_populates="meals")

class BodyLog(Base):
    __tablename__ = "body_logs"

    id         = Column(Integer, primary_key=True, index=True)
    user_id    = Column(Integer, ForeignKey("users.id"), nullable=False)
    date       = Column(Date, default=datetime.date.today)
    weight     = Column(Float, nullable=True)   # in kg
    chest      = Column(Float, nullable=True)   # in cm
    waist      = Column(Float, nullable=True)
    hips       = Column(Float, nullable=True)
    arms       = Column(Float, nullable=True)
    notes      = Column(String, nullable=True)

    owner      = relationship("User", back_populates="body_logs")