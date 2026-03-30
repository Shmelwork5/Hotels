from datetime import date

from fastapi import APIRouter, Request, Depends

from app.bookings.dao import BookingDAO
from app.database import async_session_maker
from app.bookings.models import Bookings
from sqlalchemy import select
from app.bookings.schemas import SBooking
from app.exceptions import RoomCannotBeBooked
from app.tasks.tasks import send_booking_email
from app.users.dao import UserDAO
from app.users.dependencies import get_current_user
from app.users.models import User

from fastapi_cache.decorator import cache



router = APIRouter(
    prefix="/bookings",
    tags=["Bookings_Hotels"]
)

@router.get("")
async def get_bookings_by_usid(user:User = Depends(get_current_user)):# -> list[SBooking]:
    print(user, type(user))
    return await BookingDAO().find_all(user_id=user.id)

@router.post("")
async def add_booking(
        room_id: int, date_from: date, date_to: date,
        user:User =Depends(get_current_user)):
        booking_add = await BookingDAO.add(user.id , room_id, date_from, date_to)
        if not booking_add:
            raise RoomCannotBeBooked  #заменить
        booking_dict = SBooking.model_validate(booking_add).model_dump()
        send_booking_email.delay(user.email,booking_dict)
        return booking_dict


@router.get("/get_bookings")
@cache(expire=120)
async def get_bookings_and_rooms(user:User = Depends(get_current_user)):
    get_bookings= await BookingDAO.get_rooms_info(user_id=user.id)
    if not get_bookings:
        raise RoomCannotBeBooked    #заменить
    return get_bookings











    # async with async_session_maker() as session:
    #     query =select(Bookings)
    #     result = await session.execute(query)
    #     return result.scalars().all()





