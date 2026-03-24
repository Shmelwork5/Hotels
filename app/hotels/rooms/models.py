from app.database import Base
from sqlalchemy import Column, INTEGER, String, JSON,ForeignKey


class Rooms(Base):
    __tablename__ = "rooms"
    id = Column(INTEGER, primary_key=True, nullable=False)
    hotel_id = Column(INTEGER, ForeignKey("hotels.id"))
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    price = Column(INTEGER, nullable=False)
    services = Column(JSON, nullable=True)
    quantity = Column(INTEGER, nullable=False)
    image_id = Column(INTEGER)
