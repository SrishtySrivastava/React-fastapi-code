from sqlalchemy import create_engine,DeclarativeBase
from sqlalchemy.orm import sessionmaker
DATABASE_URL = "postgresql://postgres:admin@localhost:5432/student_db"
engine=create_engine(DATABASE_URL)
Session=sessionmaker(bind=engine,autocomit=False)
base=DeclarativeBase()
def get_data():
    db_session=Session()
    try:
        yield db_session
    finally:
        db_session.close()
        

