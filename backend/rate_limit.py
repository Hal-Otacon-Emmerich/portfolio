from datetime import datetime, timedelta, timezone

from sqlalchemy import delete, func, select
from sqlalchemy.orm import Session

import models

class LoginLimiter():
    def __init__(self, max_attempts: int, window_seconds: int):
        self.max_attempts = max_attempts
        self.window_seconds = window_seconds

    def _window_start(self) -> datetime:
        return datetime.now(timezone.utc) - timedelta(seconds=self.window_seconds)

    def is_blocked(self, db: Session, ip: str) -> bool:        
        count = db.scalar(
            select(func.count())
            .select_from(models.LoginFailure)
            .where(
                models.LoginFailure.ip == ip,
                models.LoginFailure.created_at > self._window_start()
            )
        )
        
        return count >= self.max_attempts

    def add_failure(self, db: Session, ip: str) -> None:
        db.execute(delete(models.LoginFailure).where(
            models.LoginFailure.created_at <= self._window_start()
        ))
        db.add(models.LoginFailure(
            ip=ip,
            created_at=datetime.now(timezone.utc)
        ))
        db.commit()

    def reset(self, db: Session, ip: str) -> None:
        db.execute(delete(models.LoginFailure).where(models.LoginFailure.ip == ip))
        db.commit()

login_limiter = LoginLimiter(max_attempts=5, window_seconds=300)