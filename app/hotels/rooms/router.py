from datetime import date

from fastapi import APIRouter, HTTPException
from sqlalchemy import delete

from app.dao.base import BaseDAO
from app.exceptions import RoomCannotBeBooked, RoomNotFoundException
from app.hotels.dao import HotelsDAO, HotelRepository
from app.hotels.models import Hotels
from app.hotels.rooms.dao import RoomsDAO, RoomsRepository
from app.hotels.rooms.schemas import SRooms
from app.hotels.schemas  import SHotel

from fastapi_cache.decorator import cache

router = APIRouter(
    prefix="/rooms",
    tags=["rooms"]
)

@router.get("/")
@cache(expire=120)
async def get_rooms_by_hotelid_date(hotel_id:int,date_from:date,date_to:date):

    availible_rooms = await RoomsRepository.get_rooms_by_date(hotel_id, date_from, date_to)

    if availible_rooms:
        return availible_rooms
    else:
        raise RoomNotFoundException


@router.get("/name")
async def get_rooms_data_by_name(name):
    get_rooms=await RoomsDAO.get_rooms_by_name(name)
    return get_rooms

@router.post("/add")
async def add_rooms_data(rooms:SRooms):
    room_data=rooms.model_dump()
    await RoomsDAO.add(room_data)

@router.get("/forupdate_delete")
async def get_rooms_by_id(room_id:int):
    get_rooms = await RoomsDAO.find_by_id(room_id)
    if not get_rooms:
        raise RoomNotFoundException
    return get_rooms


@router.patch("/update")
async def update_rooms_data(room_id:int, rooms:SRooms):
    access_room = await RoomsDAO.find_by_id(room_id)
    if not access_room:
        raise RoomNotFoundException

    hotel_data = rooms.model_dump()
    await RoomsDAO.update(room_id, **hotel_data)


@router.delete("/delete")
async def delete_rooms_data(room_id:int):
        access_room = await RoomsDAO.find_by_id(room_id)
        if not access_room:
            raise RoomNotFoundException
        await RoomsDAO.delete(room_id)


