from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app.dependencies import get_current_user
from app.models import User
from app.schemas import MessageResponse, Token, UserCreate, UserLogin, UserResponse
from app.security import create_access_token, hash_password, verify_password

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="FastAPI JWT Auth Demo",
    description="A simple registration and login API using FastAPI, SQLite, and JWT.",
    version="1.0.0",
)

@app.get("/hello", response_model=MessageResponse)
def hello(name: str = None):
    return {"message": f"Hello, {name}!"}

@app.get("/", response_model=MessageResponse)
def root():
    return {"message": "Auth demo is running. Open /docs to test the API."}


@app.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register_user(payload: UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == payload.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User with this email already exists",
        )

    user = User(
        name=payload.name,
        email=payload.email,
        hashed_password=hash_password(payload.password),
        role=payload.role,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@app.post("/login", response_model=Token)
def login_user(payload: UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == payload.email).first()
    if user is None or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
        )

    access_token = create_access_token(subject=user.email, role=user.role)
    return {"access_token": access_token, "token_type": "bearer"}


@app.get("/me", response_model=UserResponse)
def read_current_user(current_user: User = Depends(get_current_user)):
    return current_user


@app.get("/users-count")
def get_users_count(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    count = db.query(User).count()
    return {"total_users": count}


@app.get("/admin", response_model=MessageResponse)
def admin_only(current_user: User = Depends(get_current_user)):
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admins can access this endpoint",
        )

    return {"message": f"Welcome admin {current_user.name}"}
