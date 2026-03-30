from sqlalchemy.orm import Session
from models.user import User
from schemas import UserCreate
from passlib.context import CryptContext

# Use bcrypt+SHA256 for new passwords (avoids bcrypt's 72-byte limit),
# but keep plain bcrypt verification for existing stored hashes.
pwd_context = CryptContext(schemes=["bcrypt_sha256", "bcrypt"], deprecated="auto")

def get_password_hash(password):
    return pwd_context.hash(password)

def create_user(db: Session, user: UserCreate):
    db_user = User(
        username=user.username,
        email=user.email,
        hashed_password=get_password_hash(user.password)
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def authenticate_user(db: Session, username: str, password: str):
    user = db.query(User).filter(User.username == username).first()
    if user and pwd_context.verify(password, user.hashed_password):
        return user
    return None

def get_user_by_id(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()
