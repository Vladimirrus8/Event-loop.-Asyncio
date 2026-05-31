import os
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, JSON, String

POSTGRES_USER = os.getenv("POSTGRES_USER", "swapi")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "secret")
POSTGRES_DB = os.getenv("POSTGRES_DB", "swapi")
POSTGRES_HOST = os.getenv("POSTGRES_HOST", "localhost")
POSTGRES_PORT = os.getenv("POSTGRES_PORT", "5431")

PG_DSN = f"postgresql+asyncpg://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}"

engine = create_async_engine(PG_DSN, echo=True)
DbSession = async_sessionmaker(bind=engine, expire_on_commit=False)

Base = declarative_base()


class SwapiPeople(Base):
    __tablename__ = "swapi_people"

    id = Column(Integer, primary_key=True)
    name = Column(String(200))
    birth_year = Column(String(50), nullable=True)
    eye_color = Column(String(50), nullable=True)
    gender = Column(String(50), nullable=True)
    hair_color = Column(String(50), nullable=True)
    homeworld = Column(String(500), nullable=True)
    mass = Column(String(20), nullable=True)
    skin_color = Column(String(100), nullable=True)
    json = Column(JSON, nullable=True)


async def open_orm():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def close_orm():
    await engine.dispose()