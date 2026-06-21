import os
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .database import Base, engine
from .routers import sessions, stats

# Import models so they are registered with Base.metadata before create_all.
from . import models  # noqa: F401


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="FocusFlip API",
    version="1.0.0",
    description="Anonymous gameplay-stats backend for the FocusFlip memory game.",
    lifespan=lifespan,
)

# CORS: allow the mobile app (and dev tools) to call the API. Configurable via env.
_origins = os.getenv("CORS_ALLOW_ORIGINS", "*")
allow_origins = ["*"] if _origins.strip() == "*" else [o.strip() for o in _origins.split(",")]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allow_origins,
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(sessions.router)
app.include_router(stats.router)
