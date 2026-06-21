from datetime import datetime, timezone

from sqlalchemy import DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .database import Base


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


class Device(Base):
    __tablename__ = "devices"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=_utcnow)

    sessions: Mapped[list["GameSession"]] = relationship(
        back_populates="device", cascade="all, delete-orphan"
    )


class GameSession(Base):
    __tablename__ = "game_sessions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    device_id: Mapped[str] = mapped_column(
        String, ForeignKey("devices.id"), index=True, nullable=False
    )
    theme: Mapped[str] = mapped_column(String, nullable=False)
    grid_size: Mapped[str] = mapped_column(String, nullable=False)
    time_seconds: Mapped[int] = mapped_column(Integer, nullable=False)
    moves: Mapped[int] = mapped_column(Integer, nullable=False)
    completed_at: Mapped[datetime] = mapped_column(DateTime, default=_utcnow)

    device: Mapped["Device"] = relationship(back_populates="sessions")
