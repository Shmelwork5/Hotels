import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]  # C:\coding\Python
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import datetime
import json

import pytest
from sqlalchemy import insert

from app.config import settings
from app.database import Base, async_session_maker, engine
from app.users.models import User
from app.hotels.models import Hotels
from app.hotels.rooms.models import Rooms
from app.bookings.models import Bookings


@pytest.fixture(scope="session", autouse=True)
async def prepare_database():
    assert settings.MODE == "TEST"

    # Проверяем, что все модели импортированы
    registered = list(Base.metadata.tables.keys())
    required = {"hotels", "rooms", "users", "bookings"}
    missing = required - set(registered)
    if missing:
        raise RuntimeError(f"Модели не импортированы: {missing}")


    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)


    # Теперь отдельно вставляем данные (используем новую сессию, но таблицы уже существуют)
    def open_mock_json(model: str):
        with open(f"app/tests/mock_{model}.json", encoding='utf-8') as f:
            return json.load(f)

    hotels = open_mock_json("hotels")
    rooms = open_mock_json("rooms")
    users = open_mock_json("users")
    bookings = open_mock_json("booking")

    for booking in bookings:
        booking["date_from"] = datetime.datetime.strptime(booking["date_from"], "%Y-%m-%d")
        booking["date_to"] = datetime.datetime.strptime(booking["date_to"], "%Y-%m-%d")

    async with async_session_maker() as session:
        async with session.begin():
            await session.execute(insert(Hotels), hotels)
            await session.execute(insert(User), users)
            await session.execute(insert(Rooms), rooms)
            await session.execute(insert(Bookings), bookings)