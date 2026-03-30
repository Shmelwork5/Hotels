from datetime import date


from app.database import async_session_maker, engine
from app.bookings.models import Bookings
from sqlalchemy import select, and_, or_, func, insert
from app.dao.base import BaseDAO
from app.hotels.rooms.models import Rooms


class BookingDAO(BaseDAO):
    model = Bookings

    @classmethod
    async def add(cls,
                  user_id: int,
                  room_id: int,
                  date_from: date,
                  date_to: date):
        async with async_session_maker() as session:

            booked_rooms = select(Bookings).where(
                and_(
                    Bookings.room_id==room_id,
                    or_(
                        and_(
                            Bookings.date_from >= date_from,
                            Bookings.date_from <= date_to
                        ),
                        and_(
                            Bookings.date_from <= date_from,
                            Bookings.date_to > date_from
                        ),
                    )
                )
            ).cte("booked_rooms")

            get_rooms_left = select(
                (Rooms.quantity - func.count(booked_rooms.c.room_id)).label("get_rooms_left")
                ).select_from(Rooms).join(
                    booked_rooms, booked_rooms.c.room_id == Rooms.id
                ).where(Rooms.id==room_id).group_by(
                    Rooms.quantity, booked_rooms.c.room_id
                )

            #print(get_rooms_left.compile(engine, compile_kwargs={"literal_binds":True}))
            get_rooms_left = await session.execute(get_rooms_left)

            rooms_left:int = get_rooms_left.scalar()
            #print(rooms_left)
            if not rooms_left or rooms_left > 0:
                get_price = select(Rooms.price).filter_by(id=room_id)
                price = await session.execute(get_price)
                price : int = price.scalar()
                add_booking = insert(Bookings).values(
                    room_id=room_id,
                    user_id=user_id,
                    date_from=date_from,
                    date_to=date_to,
                    price=price
                ).returning(Bookings)
                new_booking = await session.execute(add_booking)
                await session.commit()

                return new_booking.scalar()
            else:
                return None


    @classmethod
    async def get_rooms_info(cls,user_id:int):
        async with async_session_maker() as session:
            query = (
                select(
                    Bookings,
                    Rooms.image_id,
                    Rooms.services,
                    Rooms.description,
                    Rooms.name
                )
                .join(Rooms, Bookings.room_id == Rooms.id)
                .where(Bookings.user_id == user_id)
            )

            result = await session.execute(query)
            rows = result.all()

            bookings_list = []
            for row in rows:
                booking = row[0]
                bookings_list.append({
                    'id': booking.id,
                    'user_id': booking.user_id,
                    'room_id': booking.room_id,
                    'date_from': booking.date_from,
                    'date_to': booking.date_to,
                    'price': booking.price,
                    'total_cost': booking.total_cost,
                    'total_days': booking.toral_days,
                    'name': row.name,
                    'image_id': row.image_id,
                    'services': row.services,
                    'description': row.description,

                })

            return bookings_list






    # @classmethod
    # async def find_all(cls):
    #     async with async_session_maker() as session:
    #         query = select(Bookings)
    #         bookings = await session.execute(query)
    #         return bookings.scalars().all()



