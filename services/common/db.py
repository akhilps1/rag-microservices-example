from sqlalchemy import create_engine
import os

DATABASE_URL = (
    f"postgresql+psycopg://"
    f"{os.getenv('DB_USER','escte')}:"
    f"{os.getenv('DB_PASSWORD','escte')}@"
    f"{os.getenv('DB_HOST','postgres')}/"
    f"{os.getenv('DB_NAME','ragdb')}"
)

engine = create_engine(
    DATABASE_URL,
    pool_size=10,
    max_overflow=20,
    pool_pre_ping=True,  
    future=True,
)