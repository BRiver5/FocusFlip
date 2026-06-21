from fastapi import APIRouter, Depends, Query
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import GameSession
from ..schemas import BestRecord, StatPoint, StatsOut

router = APIRouter(prefix="/api/v1", tags=["stats"])


@router.get("/stats/{device_id}", response_model=StatsOut)
def get_stats(
    device_id: str,
    points_limit: int = Query(30, ge=1, le=200),
    db: Session = Depends(get_db),
) -> StatsOut:
    total_games = db.scalar(
        select(func.count())
        .select_from(GameSession)
        .where(GameSession.device_id == device_id)
    ) or 0

    total_time = db.scalar(
        select(func.coalesce(func.sum(GameSession.time_seconds), 0)).where(
            GameSession.device_id == device_id
        )
    ) or 0

    best_rows = db.execute(
        select(
            GameSession.theme,
            GameSession.grid_size,
            func.min(GameSession.time_seconds),
            func.min(GameSession.moves),
            func.count(),
        )
        .where(GameSession.device_id == device_id)
        .group_by(GameSession.theme, GameSession.grid_size)
    ).all()

    bests = [
        BestRecord(
            theme=theme,
            grid_size=grid_size,
            best_time_seconds=int(best_time),
            best_moves=int(best_moves),
            games_played=int(count),
        )
        for theme, grid_size, best_time, best_moves, count in best_rows
    ]

    point_rows = db.scalars(
        select(GameSession)
        .where(GameSession.device_id == device_id)
        .order_by(GameSession.completed_at.desc(), GameSession.id.desc())
        .limit(points_limit)
    ).all()

    # Return chronological (oldest -> newest) for charting.
    points = [
        StatPoint(
            date=row.completed_at,
            time_seconds=row.time_seconds,
            moves=row.moves,
        )
        for row in reversed(point_rows)
    ]

    return StatsOut(
        total_games=int(total_games),
        total_time_played_seconds=int(total_time),
        bests=bests,
        points=points,
    )
