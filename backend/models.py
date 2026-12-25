from typing import Any
from sqlalchemy import ForeignKey, JSON, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base
from datetime import datetime

class StackGroup(Base):
    __tablename__ = "stack_groups"

    id: Mapped[str] = mapped_column(primary_key=True)
    category: Mapped[str]
    position: Mapped[int]
    lines: Mapped[list["StackLine"]] = relationship(
        back_populates="group",
        cascade="all, delete-orphan",
        order_by="StackLine.position"
    )

class StackLine(Base):
    __tablename__ = "stack_lines"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    group_id: Mapped[str] = mapped_column(ForeignKey("stack_groups.id", ondelete="CASCADE", onupdate="CASCADE"))
    name: Mapped[str]
    position: Mapped[int]
    group: Mapped["StackGroup"] = relationship(back_populates="lines")

class Experience(Base):
    __tablename__ = "experience"

    id: Mapped[str] = mapped_column(primary_key=True)
    position: Mapped[int]
    period: Mapped[Any] = mapped_column(JSON)
    role: Mapped[Any] = mapped_column(JSON)
    company: Mapped[Any] = mapped_column(JSON)
    summary: Mapped[Any] = mapped_column(JSON)
    pitch: Mapped[Any] = mapped_column(JSON)
    facts: Mapped[Any] = mapped_column(JSON)
    stack: Mapped[Any] = mapped_column(JSON)
    metrics: Mapped[Any] = mapped_column(JSON)
    task: Mapped[Any] = mapped_column(JSON)
    done: Mapped[Any] = mapped_column(JSON)
    challenge: Mapped[Any] = mapped_column(JSON)
    learned: Mapped[Any] = mapped_column(JSON)
    timeline: Mapped[Any] = mapped_column(JSON)
    recommendation_url: Mapped[str | None]
    verification: Mapped[str]

class Profile(Base):
    __tablename__ = "profile"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[Any] = mapped_column(JSON)
    headline: Mapped[Any] = mapped_column(JSON)
    status: Mapped[Any] = mapped_column(JSON)
    location: Mapped[Any] = mapped_column(JSON)
    primary_stack: Mapped[str]
    secondary_stack: Mapped[str]
    about: Mapped[Any] = mapped_column(JSON)
    resume_url: Mapped[Any] = mapped_column(JSON)
    contacts: Mapped[Any] = mapped_column(JSON)

class Project(Base):
    __tablename__ = "project"

    slug: Mapped[str] = mapped_column(primary_key=True)
    position: Mapped[int]
    code: Mapped[str]
    number: Mapped[str]
    status: Mapped[Any] = mapped_column(JSON)
    variant: Mapped[str]
    title: Mapped[Any] = mapped_column(JSON)
    summary: Mapped[Any] = mapped_column(JSON)
    specs: Mapped[Any] = mapped_column(JSON)
    links: Mapped[Any] = mapped_column(JSON)
    detail: Mapped[Any | None] = mapped_column(JSON(none_as_null=True))

class LoginFailure(Base):
    __tablename__ = "login_failures"

    id: Mapped[int] = mapped_column(primary_key=True)
    ip: Mapped[str] = mapped_column(index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))