from datetime import date

from sqlalchemy.sql.functions import coalesce

from app.database import async_session_maker, engine
from app.bookings.models import Bookings
from sqlalchemy import select, and_, or_, func, insert, delete, update
from app.dao.base import BaseDAO
from app.hotels.models import Hotels
from app.hotels.rooms.models import Rooms


class RoomsDAO(BaseDAO):
    model = Rooms

    #@classmethod
    #async def add_rooms(cls, rooms: dict):
    #    async with async_session_maker() as session:
    #        add_rooms = insert(Rooms).values(**rooms)
    #        await session.execute(add_rooms)
    #        await session.commit()

    @classmethod
    async def get_rooms_by_name(cls, name: str):
        async with async_session_maker() as session:
            get_rooms = select(cls.model).where(
                cls.model.name.ilike(f"%{name}%"))
            get_rooms = await session.execute(get_rooms)
            return get_rooms.scalars().all()

    #@classmethod
    #async def update_rooms(cls, room_id: int, **rooms):
    #    async with async_session_maker() as session:
    #        update_rooms = update(cls.model).where(cls.model.id == room_id).values(**rooms)
    #        await session.execute(update_rooms)
     #       await session.commit()
     #       return True

    #@classmethod
    #async def delete_rooms(cls, room_id: int):
    #    async with async_session_maker() as session:
     #       delete_room = delete(cls.model).where(cls.model.id == room_id)
     #       await session.execute(delete_room)
     #       await session.commit()
     #       return True

class RoomsRepository(BaseDAO):
    model = Rooms

    #@classmethod
    #async def get_rooms_by_hotelid(cls, hotel_id):
    #    async with async_session_maker() as session:
    #        get_rooms = await session.execute(select(Rooms).where(Rooms.hotel_id==hotel_id))
    #        rooms =  list(get_rooms.scalars().all())
    #        return rooms

    @classmethod
    async def get_rooms_by_date(cls, hotel_id:int,date_from:date,date_to:date):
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
                .where(Rooms.hotel_id == hotel_id)
            )

            result = await session.execute(stmt)
            rooms_data = result.all()

            total_days = (date_to - date_from).days
            available_rooms = []

            for room, booked_count in rooms_data:
                rooms_left = room.quantity - booked_count

                if rooms_left > 0:
                    available_rooms.append({
                        "room_id": room.id,
                        "hotel_id": room.hotel_id,
                        "description": room.description,
                        "price": room.price,
                        "services": room.services,
                        "quantity": room.quantity,
                        "image_id": room.image_id,
                        "rooms_left": rooms_left,
                        "total_cost": room.price * total_days,
                    })

            return available_rooms if available_rooms else None
