from fastapi import HTTPException, status

UserAlreadyExistsException = HTTPException(status_code=409, detail="Пользователь уже существует")

IncorrectEmailOrPasswordException = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Неверная почта или пароль")

TokenExpiredException = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Токен истек")

TokenAbsentException = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Токен отсутствует")

IncorrectTokenFormatException = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Неверный формат токена")

UserIsNotPresentException=HTTPException(status_code=401, detail="Invalid token")

RoomCannotBeBooked = HTTPException(status_code=status.HTTP_409_CONFLICT,detail="Нет свободных номеров")

RoomNotFoundException = HTTPException(status_code=404, detail=f"Комнаты  не найдены")

HotelNotFoundException = HTTPException(status_code=404, detail=f"Отель  не найден")

