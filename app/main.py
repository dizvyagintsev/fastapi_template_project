from fastapi import FastAPI, APIRouter

from app.routers import health, users

app = FastAPI()
api = APIRouter(prefix="/api/v1")

api.include_router(health.router)
api.include_router(users.router)
