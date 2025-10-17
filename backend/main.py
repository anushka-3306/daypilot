from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import Base, engine
from .routers import users, timetable,weather,news,calender

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or ["http://localhost:8080"] if you want to restrict it
    allow_credentials=True,
    allow_methods=["*"],  # <-- THIS lets OPTIONS pass
    allow_headers=["*"],
)
Base.metadata.create_all(bind=engine)

app.include_router(users.router)
app.include_router(timetable.router)
app.include_router(weather.router)
app.include_router(news.router)
app.include_router(calender.router)

@app.get("/")
def root():
    return {"message": "FastAPI backend running"}
