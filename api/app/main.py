from fastapi import FastAPI
from app.routers import auth
from app.database import engine, Base

app = FastAPI(title="FastAPI Auth Server")

app.include_router(auth.router)

