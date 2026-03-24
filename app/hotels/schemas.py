
from pydantic import BaseModel
from typing import List


class SHotel(BaseModel):

    name:str
    location:str
    services:List[str]
    rooms_quantity:int
    image_id:int