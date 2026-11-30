from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base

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
    stack: Mapped[str]
    position: Mapped[int]
    group: Mapped["StackGroup"] = relationship(back_populates="lines")