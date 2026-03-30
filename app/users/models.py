from app.database import Base
from sqlalchemy import Column, INTEGER, String

from sqlalchemy.orm import relationship

class User(Base):

    __tablename__ = "users"

    id= Column(INTEGER, primary_key=True ,nullable=False)
    email= Column(String, nullable=False)
    hashed_password= Column(String, nullable=False)

    booking = relationship("Bookings",  back_populates="user")

    def __str__(self):
        return f"User: {self.email}"