from typing import Annotated, Literal
from contextlib import asynccontextmanager
from fastapi import (
    FastAPI,
    HTTPException,
    Query,
    status,
    Response,
    Cookie,
    Header,
    Path,
)
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field, field_validator, StringConstraints

from db import create_db_and_tables, SessionDep
from models import Room, RoomBase, RoomUpdate, RoomPublic
from sqlmodel import select, col

openapi_tags = [{"name": "rooms", "description": "Operations with rooms"}]


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield


app = FastAPI(
    lifespan=lifespan,
    title="Rent a Room API",
    description="Book a stay in a house or room",
    version="1.0.0",
    contact={"name": "Pro", "email": "test@gmail.com"},
    openapi_tags=openapi_tags,
)

app.mount("/assets/", StaticFiles(directory="assets"), name="assets")


class AppCookies(BaseModel):
    theme: Literal["light", "dark"] = "dark"
    language: Literal["en", "ru", "am"] = "en"


class AppHeaders(BaseModel):
    user_agent: str | None = None


class RoomQueryParams(BaseModel):
    max_price: int | None = Field(
        default=None, ge=10, le=10_000, examples=[100, 2000, 10_000]
    )
    search: Annotated[str | None, StringConstraints(to_lower=True)] = Field(
        default=None,
        min_length=3,
        max_length=10,
        title="Search param",
        description="Describes param",
        examples=["sunny", "bedroom", "house"],
    )
    limit: int = Field(default=10, ge=1, le=100)
    offset: int = Field(default=0, ge=0)

    @field_validator("search")
    @classmethod
    def fail_if_funny(cls, search: str):
        if "lol" in search:
            raise ValueError("No funny business allowed")
        return search


RoomId = Annotated[int, Path(ge=1)]


@app.get("/", status_code=status.HTTP_200_OK)
def root(
    app_cookies: Annotated[AppCookies, Cookie()],
    headers: Annotated[AppHeaders, Header()],
    session: SessionDep,
):
    session.exec(select(6)).one()

    greetings = {
        "en": "Welcom to rent room",
        "ru": "Dabro pojalovat",
        "am": "Bari galus",
    }
    greeting = greetings.get(app_cookies.language)

    return {"message": greeting, "user_agent": headers.user_agent}


@app.post(
    "/rooms",
    status_code=status.HTTP_201_CREATED,
    tags=["rooms"],
    response_model=RoomPublic,
)
def create_room(session: SessionDep, room: RoomBase):
    validated_room = Room.model_validate(room)
    session.add(validated_room)
    session.commit()
    session.refresh(validated_room)
    return validated_room


@app.get(
    "/rooms",
    status_code=status.HTTP_200_OK,
    tags=["rooms"],
    summary="List all available rooms",
    description="Returns all rooms. Supports filtering by price and search term.",
    response_description="A list of rooms matching the filter criteria",
    response_model=list[RoomPublic],
)
def get_rooms(session: SessionDep, params: Annotated[RoomQueryParams, Query()]):
    statement = select(Room)

    if params.max_price:
        statement = statement.where(Room.price_per_night <= params.max_price)

    if params.search:
        # statement = statement.where(func.lower(Room.name).contains(params.search))
        statement = statement.where(col(Room.name).ilike(f"%{params.search}%"))

    statement = statement.limit(params.limit).offset(params.offset).order_by(Room.id)

    return session.exec(statement).all()


@app.get(
    "/rooms/{room_id}",
    status_code=status.HTTP_200_OK,
    tags=["rooms"],
    response_model=RoomPublic,
)
def get_room(session: SessionDep, room_id: RoomId):
    room = session.get(Room, room_id)
    if not room:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Room not found"
        )
    return room


@app.patch("/rooms/{room_id}", status_code=status.HTTP_200_OK, tags=["rooms"])
def update_room(session: SessionDep, room_id: RoomId, room_payload: Room) -> Room:
    room = session.get(Room, room_id)
    if not room:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Room not found"
        )

    room.sqlmodel_update(room_payload)
    session.add(room)
    session.commit()
    session.refresh(room)
    return room


@app.delete("/rooms/{room_id}", status_code=status.HTTP_200_OK, tags=["rooms"])
def delete_room(session: SessionDep, room_id: RoomId):
    room = session.get(Room, room_id)
    if not room:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Room not found"
        )
    session.delete(room)
    session.commit()
    return {"message": "Room deleted successfully"}


@app.get("/preferences", status_code=status.HTTP_200_OK, tags=["preferences"])
def set_preferences(response: Response):
    app_cookies = AppCookies()

    response.set_cookie(key="theme", value=app_cookies.theme)
    response.set_cookie(key="language", value=app_cookies.language)
    return {"message": "Preferences updated"}
