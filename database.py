

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-75729d770bdc43988000529fa4c2ae80-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzE0MTEzMTgsInAiOnsicm9hIjp7Im5zIjpbImRhZjRmNzY3LTA0ZTAtNGQ3OC1hZDdlLWYwMDg5ZWZiODMwOCJdfSwicnciOnsibnMiOlsiZGFmNGY3NjctMDRlMC00ZDc4LWFkN2UtZjAwODllZmI4MzA4Il19fSwicmlkIjoiNWE5OWE1ZDEtZGFkYS00Yzk3LTljNzQtODVmMTIwMmI5MDk3In0.ScXAqA6clTt2sVC9eWWe4roP8OAOYVVEHIwDgIQfLALvLaveCZb7ut6DrzzcUk6xgGEiNU-8Vr3phO6f__QZAw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

