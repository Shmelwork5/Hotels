#import hashlib

from datetime import datetime, timedelta, timezone

from jose import jwt
#from passlib.context import CryptContext
from pwdlib import PasswordHash
from pydantic import EmailStr

from app.users.dao import UserDAO
from app.config import settings

password_hash = PasswordHash.recommended()
#pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")



def get_password_hash(password):
    return password_hash.hash(password)

# def get_password_hash(password: str) -> str:
#     password = hashlib.sha256(password.encode()).hexdigest()
#     return pwd_context.hash(password)

def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)

# def verify_password(plain_password, hashed_password: str) -> bool:
#     return pwd_context.verify(plain_password, hashed_password)

def create_access_token(data:dict) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) +timedelta(minutes=30)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRETKEY, algorithm=settings.ALGORITM)
    return encoded_jwt


async def authenticate_user(email:EmailStr, password:str):
    user = await UserDAO().find_one_or_none(email=email)
    if not user or not verify_password(password, user.hashed_password):
        return None
    return user