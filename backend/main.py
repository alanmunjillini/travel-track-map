from typing import List

from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

import models, schemas
from database import Base, engine, get_db
from redis_cache import get_redis_client


Base.metadata.create_all(bind=engine)

app = FastAPI(title="Travel Track Map API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {"message": "Travel Track Map API is running"}


@app.get("/places", response_model=List[schemas.Place])
def get_places(db: Session = Depends(get_db)):
    r = get_redis_client()
    if r:
        cached = r.get("places_all")
        if cached:
            import json

            return [schemas.Place(**item) for item in json.loads(cached)]

    places = db.query(models.Place).all()

    r = get_redis_client()
    if r:
        import json

        r.set("places_all", json.dumps([schemas.Place.from_orm(p).dict() for p in places]))

    return places


@app.post("/places", response_model=schemas.Place)
def create_place(place: schemas.PlaceCreate, db: Session = Depends(get_db)):
    db_place = models.Place(
        lat=place.lat,
        lng=place.lng,
        city=place.city,
        note=place.note,
    )
    db.add(db_place)
    db.commit()
    db.refresh(db_place)

    r = get_redis_client()
    if r:
        r.delete("places_all")

    return db_place

