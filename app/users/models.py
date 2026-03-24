from app.database import Base
from sqlalchemy import Column, INTEGER, String

class User(Base):

    __tablename__ = "users"

    id= Column(INTEGER, primary_key=True ,nullable=False)
    email= Column(String, nullable=False)
    hashed_password= Column(String, nullable=False)