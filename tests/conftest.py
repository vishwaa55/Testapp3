"""Shared pytest fixtures using isolated temporary SQLite databases."""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database import Base, get_db
from app.main import app
from scripts.seed_demo_data import ensure_sample_files, seed_database


@pytest.fixture()
def db_session(tmp_path):
    """Create a fresh temporary SQLite database and seed deterministic demo data."""
    db_file = tmp_path / "test_meridian.db"
    engine = create_engine(
        f"sqlite:///{db_file.as_posix()}",
        connect_args={"check_same_thread": False},
    )
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base.metadata.create_all(bind=engine)
    ensure_sample_files()

    session = TestingSessionLocal()
    seed_database(session, reset=False)
    try:
        yield session
    finally:
        session.close()
        engine.dispose()


@pytest.fixture()
def client(db_session):
    """Provide a FastAPI TestClient wired to the temporary database session."""
    def override_get_db():
        try:
            yield db_session
        finally:
            pass

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
