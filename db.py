from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DB_PATH = Path(__file__).resolve().parent / "URLs.db"
DB_url = f"sqlite:///{DB_PATH.as_posix()}"
engine = create_engine(DB_url, connect_args={"check_same_thread": False})

session_local = sessionmaker(bind=engine)

#dependency db session
def get_db():
    db = session_local()
    try:
        yield db
    finally:
        db.close()



