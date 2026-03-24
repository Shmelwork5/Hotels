
from app.database import Base
from sqlalchemy import Column, INTEGER, String, JSON,ForeignKey


class Hotels(Base):
    __tablename__ = 'hotels'

    id=Column(INTEGER, primary_key=True)
    name=Column(String, nullable=False)
    location=Column(String, nullable=False)
    services=Column(JSON)
    rooms_quantity=Column(INTEGER, nullable=False)
    image_id=Column(INTEGER)

