from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
DATABASE="sqlite:///expense.db"
engine=create_engine(DATABASE)

SessionLocal=sessionmaker(autoflush=False,autocommit=False,bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

        