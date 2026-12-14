from datetime import date, datetime

from sqlalchemy import String, Text, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Task(Base):
    __tablename__ = "tasks"
    URGENT_DAYS = 3

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(256))
    description: Mapped[str | None] = mapped_column(Text)
    is_important: Mapped[bool] = mapped_column(default=False)
    deadline_at: Mapped[date]
    saved_quadrant: Mapped[str] = mapped_column("quadrant", String(2))
    completed: Mapped[bool] = mapped_column(default=False)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    completed_at: Mapped[datetime | None]

    @property
    def days_left(self) -> int:
        return (self.deadline_at - date.today()).days

    @property
    def is_urgent(self) -> bool:
        return self.days_left <= self.URGENT_DAYS

    @property
    def quadrant(self) -> str:
        if self.is_important:
            return "Q1" if self.is_urgent else "Q2"
        return "Q3" if self.is_urgent else "Q4"
