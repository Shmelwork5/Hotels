from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine

from app.admin.auth_admin import authentication_backend
from app.admin.views import UserAdmin, BookingsAdmin, HotelsAdmin, RoomsAdmin
from app.bookings.router import router as bookings_router
from app.users.router import router as users_router
from app.hotels.router import router as hotels_router
from app.hotels.rooms.router import router as rooms_router
from app.images.router import router as images_router


from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi_cache import FastAPICache
from fastapi_cache.backends.redis import RedisBackend
from redis import asyncio as aioredis

from app.config import settings

from sqladmin import Admin

@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    redis = aioredis.from_url( f"redis://{settings.REDIS_HOST}:{settings.REDIS_PORT}",encoding ="utf8" ,decode_responses=True)
    FastAPICache.init(RedisBackend(redis), prefix="cache")
    yield


app = FastAPI(lifespan=lifespan)



#app.mount("/static", StaticFiles(directory="app/static"), name="static")

app.include_router(users_router)
app.include_router(bookings_router)
app.include_router(hotels_router)
app.include_router(rooms_router)


app.include_router(images_router)

origins = [
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["GET", "POST","DELETE", "PUT","PATCH"],
    allow_headers=["Content-Type", "Authorization", "Access-Control-Request-Headers",
                   "Set-Cookie","Access-Control-Allow-Headers", "Access-Control-Allow-Origin"],

)

SYNC_DATABASE_URL = settings.DATABASE_URL.replace(
    "postgresql+asyncpg://", "postgresql://"
)

engine = create_engine(
    SYNC_DATABASE_URL,
    pool_size=5,  # Размер пула соединений
    max_overflow=10,  # Максимум дополнительных соединений
    pool_pre_ping=True,  # Проверять соединение перед использованием
    echo=False,         # Логи SQL запросов (True для отладки)
)

admin = Admin(app, engine, authentication_backend=authentication_backend)

admin.add_view(UserAdmin)
admin.add_view(BookingsAdmin)
admin.add_view(HotelsAdmin)
admin.add_view(RoomsAdmin)








