from fastapi import FastAPI, APIRouter

from app.routers import health, users

app = FastAPI(
    title="My FastAPI Application",
    description="This is a very cool API.",
)
api = APIRouter(prefix="/api/v1")

api.include_router(health.router)
api.include_router(users.router)

app.include_router(api)
