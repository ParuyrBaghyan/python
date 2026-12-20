from sqlmodel import SQLModel, Field, Relationship
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.booking import Booking

# Base model class - shared fields for all representations of a room


class RoomBase(SQLModel):
    name: str = Field()
    price_per_night: int = Field()
    bedrooms: float = Field(multiple_of=0.5)
    bathrooms: float = Field(multiple_of=0.5)


class Room(RoomBase, table=True):
    __tablename__: str = "rooms"

    id: int | None = Field(default=None, primary_key=True)

    bookings: list["Booking"] = Relationship(
        back_populates="room", passive_deletes="all"
    )


class RoomPublic(RoomBase):
    id: int


class RoomUpdate(SQLModel):
    name: str | None = None
    price_per_night: str | None = None
    bedrooms: str | None = None
    bathrooms: str | None = None
