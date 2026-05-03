

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-5f1d7d72248b42d5817c94c9a47510af-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzc4MjE1NzgsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRlZTZjLTU2MDEtN2YyZi1iMmQxLThhYjZjOTUyMTNiMiJdfSwicnciOnsibnMiOlsiMDE5ZGVlNmMtNTYwMS03ZjJmLWIyZDEtOGFiNmM5NTIxM2IyIl19fSwicmlkIjoiMTVkMzY3NTktZTFmZS00NWM2LThkMjQtMmRiMDU5NTdkMWQ4In0.o4mzRWArE3s-vO7mFlBdvNG7Yk7jckF5T-zWcYdeXNsoZvVDYtfWM5CjU1lS-3cvzXqs4iF61nUSP7a-B_L-Cg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

