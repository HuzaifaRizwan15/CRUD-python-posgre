from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine("postgresql://postgres:p4pakistan@localhost:5432/UserInfo")

SessionLocal = sessionmaker(bind=engine)