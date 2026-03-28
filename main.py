from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import Base, engine
from routers import users, workouts, diet, body

Base.metadata.create_all(bind=engine)

app = FastAPI(title="FitTrack API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users.router)
app.include_router(workouts.router)
app.include_router(diet.router)
app.include_router(body.router)

@app.get("/")
def root():
    return {"message": "FitTrack API is running 💪"}