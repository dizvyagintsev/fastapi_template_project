from fastapi import FastAPI

from app.routers import health, users

app = FastAPI()

app.include_router(health.router, prefix="/api/v1")
app.include_router(users.router, prefix="/api/v1")
