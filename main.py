from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import engine, get_db
from models import Base, User

app = FastAPI()

# Create tables
Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {"message": "FastAPI connected to PostgreSQL"}


# Insert user
@app.post("/users")
def create_user(
    name: str,
    email: str,
    db: Session = Depends(get_db)
):
    user = User(name=name, email=email)

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


# Get all users
@app.get("/users")
def get_users(db: Session = Depends(get_db)):
    return db.query(User).all()
