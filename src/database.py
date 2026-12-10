from sqlalchemy import create_engine
from sqlalchemy.orm import scoped_session, sessionmaker, declarative_base
import os

file_path = os.path.dirname(__file__)

os.makedirs(f"{file_path}/instance", exist_ok=True)
engine = create_engine(f"sqlite:///{file_path}/instance/collection.db")
db_session = scoped_session(sessionmaker(autocommit=False,
                                         autoflush=False,
                                         bind=engine))

Base = declarative_base()
Base.query = db_session.query_property()

def init_db():
    import models
    Base.metadata.create_all(bind=engine)
