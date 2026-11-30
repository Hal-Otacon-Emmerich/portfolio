from sqlalchemy import create_engine, event
from sqlalchemy.orm import DeclarativeBase, sessionmaker

DATABASE_URL = "sqlite:///portfolio.db"

engine = create_engine(
    DATABASE_URL,
    echo=True,                                   # печатать каждый SQL-запрос в терминал
    connect_args={"check_same_thread": False},   # FastAPI работает с SQLite из разных потоков
)


@event.listens_for(engine, "connect")
def _enable_foreign_keys(dbapi_conn, _):
    """Ваша PRAGMA из шага 3 — теперь для каждого соединения автоматически."""
    cursor = dbapi_conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON")
    cursor.close()


SessionLocal = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()