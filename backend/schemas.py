from pydantic import BaseModel
from typing import Literal
from datetime import datetime

class VehicleEntryCreate(BaseModel):
    vehicle_number: str
    vehicle_type: Literal['car', 'bike', 'bus']
    is_government: bool = False
    status: str = 'Paid'

class VehicleEntryResponse(VehicleEntryCreate):
    id: int
    toll_amount: float
    timestamp: datetime

    class Config:
        from_attributes = True
    