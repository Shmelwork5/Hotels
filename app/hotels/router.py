import asyncio
from datetime import date

from fastapi import APIRouter, HTTPException
from sqlalchemy import delete

from app.dao.base import BaseDAO
from app.exceptions import  HotelNotFoundException
from app.hotels.dao import HotelsDAO, HotelRepository
from app.hotels.models import Hotels
from app.hotels.schemas  import SHotel

from fastapi_cache.decorator import cache


router = APIRouter(
    prefix="/hotels",
    tags=["Hotels"]
)

@router.get("/")
@cache(expire=120)
async def get_hotels_by_loc_date( location:str, date_from:date,date_to:date):
    get_hotels_loc = await HotelRepository.find_by_location(location)
    available_hotels = []
    if not(get_hotels_loc):
        raise HotelNotFoundException

    for hotel in get_hotels_loc:
        free_hotel_data = await HotelRepository.check_free_rooms(hotel,date_from,date_to)
        if free_hotel_data:
            available_hotels.append(free_hotel_data)
    if not(available_hotels):
        raise HotelNotFoundException

    return available_hotels


@router.get("/name")
async def get_hotels_data_by_name(name):
    get_hotels=await HotelsDAO.get_hotels_by_name(name)
    return get_hotels

@router.get("/location")
async def get_hotels_data_by_location(location:str):
    get_hotels=await HotelRepository.find_by_location(location)
    return get_hotels

@router.post("/add")
async def add_hotels_data(hotel:SHotel):
    hotel_data=hotel.model_dump()
    await HotelsDAO.add(hotel_data)

@router.get("/forupdate_delete")
async def get_hotels_by_id(hotel_id:int):
    get_hotels = await HotelsDAO.find_by_id(hotel_id)
    if not get_hotels:
        raise HotelNotFoundException
    return get_hotels


@router.patch("/update")
async def update_hotel_data(hotel_id:int, hotel:SHotel):
    access_hotel = await HotelsDAO.find_by_id(hotel_id)
    if not access_hotel:
        raise HotelNotFoundException

    hotel_data = hotel.model_dump()
    await HotelsDAO.update(hotel_id, **hotel_data)


@router.delete("/delete")
async def delete_hotel_data(hotel_id:int):
        access_hotel = await HotelsDAO.find_by_id(hotel_id)
        if not access_hotel:
            raise HotelNotFoundException
        await HotelsDAO.delete(hotel_id)

