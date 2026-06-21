from datetime import datetime
from enum import Enum
from typing import List

from pydantic import BaseModel, ConfigDict, Field


class Theme(str, Enum):
    garden_harvest = "garden_harvest"
    safari_friends = "safari_friends"
    dream_pets = "dream_pets"


class GridSize(str, Enum):
    g4x4 = "4x4"
    g5x4 = "5x4"
    g6x4 = "6x4"


class SessionCreate(BaseModel):
    device_id: str = Field(..., min_length=1, max_length=64)
    theme: Theme
    grid_size: GridSize
    time_seconds: int = Field(..., ge=0)
    moves: int = Field(..., ge=0)


class SessionOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    device_id: str
    theme: str
    grid_size: str
    time_seconds: int
    moves: int
    completed_at: datetime


class SessionList(BaseModel):
    total: int
    limit: int
    offset: int
    items: List[SessionOut]


class BestRecord(BaseModel):
    theme: str
    grid_size: str
    best_time_seconds: int
    best_moves: int
    games_played: int


class StatPoint(BaseModel):
    date: datetime
    time_seconds: int
    moves: int


class StatsOut(BaseModel):
    total_games: int
    total_time_played_seconds: int
    bests: List[BestRecord]
    points: List[StatPoint]


class HealthOut(BaseModel):
    status: str
