from pydantic import BaseModel


class PlaceBase(BaseModel):
    lat: float
    lng: float
    city: str
    note: str


class PlaceCreate(PlaceBase):
    pass


class Place(PlaceBase):
    id: int

    class Config:
        orm_mode = True

