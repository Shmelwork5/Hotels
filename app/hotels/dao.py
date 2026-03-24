
from datetime import date
from typing import Optional, Any

from sqlalchemy.sql.functions import coalesce

from app.database import async_session_maker, engine
from app.bookings.models import Bookings
from sqlalchemy import select, and_, or_, func, insert, delete, update
from app.dao.base import BaseDAO
from app.hotels.models import Hotels
from app.hotels.rooms.models import Rooms





class HotelsDAO(BaseDAO):
    model = Hotels


    #@classmethod
    #async def add_hotels(cls, hotels:dict) :
    #    async with async_session_maker() as session:
     #       add_hotels=insert(Hotels).values(**hotels)
    #        await session.execute(add_hotels)
    #        await session.commit()


    @classmethod
    async def get_hotels_by_name(cls, name:str):
        async with async_session_maker() as session:
            get_hotels=select(cls.model).where(
                cls.model.name.ilike(f"%{name}%"))
            get_hotels=await session.execute(get_hotels)
            return get_hotels.scalars().all()




    #@classmethod
    #async def update_hotels(cls, hotel_id:int,**hotels):
    #    async with async_session_maker() as session:
    #        update_hotels=update(cls.model).where(cls.model.id == hotel_id).values(**hotels)
    #        await session.execute(update_hotels)
    #        await session.commit()
    #        return True

    #@classmethod
    #async def delete_hotels(cls, hotel_id: int):
     #   async with async_session_maker() as session:
     #       delete_hotel = delete(cls.model).where(cls.model.id == hotel_id)
     #       await session.execute(delete_hotel)
     #       await session.commit()
     #       return True







class HotelRepository(BaseDAO):
    model = Hotels

    @classmethod
    async def find_by_location(cls, location: str) -> list[Hotels]:
        async with async_session_maker() as session:
            query = select(Hotels).where(Hotels.location.contains(location))
            res = await session.execute(query)
            return list(res.scalars().all())

    @classmethod
    async def check_free_rooms(cls, hotel: Hotels,
                               date_from: date,
                               date_to: date) -> Optional[dict[str, Any]]:
        async with async_session_maker() as session:

            booked_subquery = (
                select(Bookings.room_id, func.count().label('booked_count'))
                .where(
                    and_(
                        Bookings.date_from < date_to,
                        Bookings.date_to > date_from
                    )
                )
                .group_by(Bookings.room_id)
                .subquery()
            )


            stmt = (
                select(
                    Rooms,
                    coalesce(booked_subquery.c.booked_count, 0).label('booked_count')
                )
                .outerjoin(booked_subquery, Rooms.id == booked_subquery.c.room_id)
                .where(Rooms.hotel_id == hotel.id)
            )

            result = await session.execute(stmt)
            rooms_data = result.all()

            rooms_left = 0
            for room, booked_count in rooms_data:
                free_in_type = room.quantity - booked_count
                if free_in_type > 0:
                    rooms_left += free_in_type

            if rooms_left > 0:
                return {
                    'hotel_id': hotel.id,
                    'hotel_name': hotel.name,
                    'location': hotel.location,
                    'services': hotel.services,
                    'rooms_quantity': hotel.rooms_quantity,
                    'image_id': hotel.image_id,
                    'rooms_left': rooms_left
                }
            return None




