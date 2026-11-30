from pathlib import Path

from sqlmodel import SQLModel, Session, create_engine

from models.events import Event


BASE_DIR = Path(__file__).resolve().parent.parent

database_file = BASE_DIR / "planner.db"
database_url = f"sqlite:///{database_file.as_posix()}"

engine = create_engine(
    database_url,
    echo=True,
    connect_args={"check_same_thread": False}
)


def conn():
    SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session
