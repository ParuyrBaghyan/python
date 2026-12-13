from typing import Annotated, Literal
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, Query, status, Response, Cookie, Header
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field, field_validator, StringConstraints

from db import create_db_and_tables, SessionDep
from sqlmodel import select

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

apartment = {
    "id": 1,
    "name": "Sunny 2-bedroom apartment",
    "price_per_night": 100,
    "bedrooms": 2,
    "bathrooms": 1,
}
house = {
    "id": 2,
    "name": "Sunny 2-bedroom apartment",
    "price_per_night": 200,
    "bedrooms": 2,
    "bathrooms": 3,
}
studio = {
    "id": 3,
    "name": "Sunny 1-bedroom studio",
    "price_per_night": 300,
    "bedrooms": 2,
    "bathrooms": 1,
}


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

    @field_validator("search")
    @classmethod
    def fail_if_funny(cls, search: str):
        if "lol" in search:
            raise ValueError("No funny business allowed")
        return search


@app.get("/", status_code=status.HTTP_200_OK)
def root(
    app_cookies: Annotated[AppCookies, Cookie()],
    headers: Annotated[AppHeaders, Header()],
    session: SessionDep,
):
    session.exec(select(6)).one

    greetings = {
        "en": "Welcom to rent room",
        "ru": "Dabro pojalovat",
        "am": "Bari galus",
    }
    greeting = greetings.get(app_cookies.language)

    return {"message": greeting, "user_agent": headers.user_agent}


@app.get(
    "/rooms",
    status_code=status.HTTP_200_OK,
    tags=["rooms"],
    summary="List all available rooms",
    description="Returns all rooms. Supports filtering by price and search term.",
    response_description="A list of rooms matching the filter criteria",
)
def get_rooms(params: Annotated[RoomQueryParams, Query()]):
    results = [apartment, house, studio]

    if params.max_price:
        results = [
            room for room in results if params.max_price >= room["price_per_night"]
        ]

    if params.search:
        results = [room for room in results if params.search in room["name"].lower()]

    return results


@app.get(
    "/rooms/mansions", status_code=status.HTTP_200_OK, tags=["rooms"], deprecated=True
)
def get_mansions(params: Annotated[RoomQueryParams, Query()]):
    results = [house]

    if params.max_price:
        results = [
            room for room in results if params.max_price >= room["price_per_night"]
        ]

    if params.search:
        results = [room for room in results if params.search in room["name"].lower()]

    return results


@app.get("/rooms/{room_id}", status_code=status.HTTP_200_OK, tags=["rooms"])
def get_room(room_id: int):
    for room in [apartment, house, studio]:
        if room["id"] == room_id:
            return room

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Room not found")


@app.get("/preferences", status_code=status.HTTP_200_OK, tags=["preferences"])
def set_preferences(response: Response):
    app_cookies = AppCookies()

    response.set_cookie(key="theme", value=app_cookies.theme)
    response.set_cookie(key="language", value=app_cookies.language)
    return {"message": "Preferences updated"}
