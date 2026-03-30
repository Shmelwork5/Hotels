from app.database import Base
from sqlalchemy import Column, INTEGER, ForeignKey, DATE,Computed

from sqlalchemy.orm import relationship

class Bookings(Base):
    __tablename__ = "bookings"

    id = Column(INTEGER, primary_key=True)
    room_id = Column(INTEGER, ForeignKey("rooms.id"))
    user_id = Column(INTEGER,ForeignKey("users.id"))
    date_from= Column(DATE,nullable=False)
    date_to= Column(DATE,nullable=False)
    price = Column(INTEGER,nullable=False)
    total_cost = Column(INTEGER,Computed("(date_to - date_from)*price")) ##chitaet database
    total_days=Column(INTEGER,Computed("date_to - date_from"))

    user=relationship("User",  back_populates="booking")
    room = relationship("Rooms", back_populates="booking")

    def __str__(self):
        return f"Booking: {self.id}"
