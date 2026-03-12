from sqlalchemy import Column, Integer, Float, Text

from database import Base


class Place(Base):
    __tablename__ = "places"

    id = Column(Integer, primary_key=True, index=True)
    lat = Column(Float)
    lng = Column(Float)
    city = Column(Text)
    note = Column(Text)

