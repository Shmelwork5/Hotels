
from app.database import async_session_maker
from sqlalchemy import select, insert, delete, update


class BaseDAO:
    model = None

    @classmethod
    async def find_by_id(cls, user_id: int) :
        async with async_session_maker() as session:
            query = select(cls.model).filter_by(id=user_id)
            res = await session.execute(query)
            return  res.scalar_one_or_none()


    @classmethod
    async def find_one_or_none(cls, **filter_by):
        async with async_session_maker() as session:
            query = select(cls.model).filter_by(**filter_by)
            res = await session.execute(query)
            return  res.scalar_one_or_none()



    @classmethod
    async def find_all(cls, **filter_by):
        async with async_session_maker() as session:
            query = select(cls.model).filter_by(**filter_by)
            res = await session.execute(query)
            return  res.scalars().all()

    @classmethod
    async def add(cls, **data):
        async with async_session_maker() as session:
            query = insert(cls.model).values(**data)
            await session.execute(query)
            await session.commit()

    @classmethod
    async def delete(cls, id: int):
        async with async_session_maker() as session:
            delete_hotel = delete(cls.model).where(cls.model.id == id)
            await session.execute(delete_hotel)
            await session.commit()
            return True

    @classmethod
    async def update(cls, id: int, **values):
        async with async_session_maker() as session:
            update_rooms = update(cls.model).where(cls.model.id == id).values(**values)
            await session.execute(update_rooms)
            await session.commit()
            return True