from sqlalchemy import create_engine, Integer, String
from sqlalchemy.orm import DeclarativeBase, mapped_column

connection = create_engine("postgresql+psycopg2://admin:1234@db:5432/database", echo=True)

class Base(DeclarativeBase):
  pass

class Notes(Base):
    __tablename__ = 'notes'

    id = mapped_column(Integer, primary_key=True)
    title = mapped_column(String(100), nullable=False)

Base.metadata.create_all(connection)