from datetime import datetime, timezone

from fastapi import Request, Depends
from jose import JWTError, jwt

from app.config import settings
from app.exceptions import TokenExpiredException, TokenAbsentException, IncorrectTokenFormatException, \
    UserIsNotPresentException
from app.users.dao import UserDAO
from app.users.models import User


def get_token(request:Request):
    token = request.cookies.get("booking_access_token")
    if not token:
        raise TokenAbsentException
    return token


async def get_current_user(token:str = Depends(get_token)): #зависимость, вызов функции
    try:
        payload=jwt.decode(token, settings.SECRETKEY, settings.ALGORITM)
    except JWTError:
        raise IncorrectTokenFormatException
    expire:str = payload.get("exp")
    if (not expire) or (int(expire) < datetime.now(timezone.utc).timestamp()):
        raise TokenExpiredException
    user_id:str = payload.get("sub")
    if not user_id:
        raise UserIsNotPresentException
    user = await UserDAO.find_by_id(int(user_id))
    if not user:
        raise UserIsNotPresentException
    return user

#async def get_current_admin_user( current_user:User = Depends(get_current_user)):
   #if current_user.role != "admin":            #Добавить роль в таблице
       #raise HTTPException(status_code=401, detail="Invalid token")
   #return current_user
