from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Device, GameSession
from ..schemas import (
    GridSize,
    HealthOut,
    SessionCreate,
    SessionList,
    SessionOut,
    Theme,
)

router = APIRouter(prefix="/api/v1", tags=["sessions"])


@router.get("/health", response_model=HealthOut)
def health() -> HealthOut:
    return HealthOut(status="ok")


@router.post("/sessions", response_model=SessionOut, status_code=201)
def create_session(payload: SessionCreate, db: Session = Depends(get_db)) -> GameSession:
    device = db.get(Device, payload.device_id)
    if device is None:
        device = Device(id=payload.device_id)
        db.add(device)
        db.flush()

    session = GameSession(
        device_id=payload.device_id,
        theme=payload.theme.value,
        grid_size=payload.grid_size.value,
        time_seconds=payload.time_seconds,
        moves=payload.moves,
    )
    db.add(session)
    db.commit()
    db.refresh(session)
    return session


@router.get("/sessions/{device_id}", response_model=SessionList)
def list_sessions(
    device_id: str,
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
    theme: Optional[Theme] = None,
    grid_size: Optional[GridSize] = None,
    db: Session = Depends(get_db),
) -> SessionList:
    filters = [GameSession.device_id == device_id]
    if theme is not None:
        filters.append(GameSession.theme == theme.value)
    if grid_size is not None:
        filters.append(GameSession.grid_size == grid_size.value)

    total = db.scalar(
        select(func.count()).select_from(GameSession).where(*filters)
    ) or 0

    rows = db.scalars(
        select(GameSession)
        .where(*filters)
        .order_by(GameSession.completed_at.desc(), GameSession.id.desc())
        .limit(limit)
        .offset(offset)
    ).all()

    return SessionList(
        total=total,
        limit=limit,
        offset=offset,
        items=[SessionOut.model_validate(r) for r in rows],
    )
