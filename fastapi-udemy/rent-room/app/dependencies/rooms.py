from typing import Annotated
from fastapi import Path, Depends
from app.dependencies.db import SessionDep
from app.models.room import Room
from app.errors import ROOM_NOT_FOUND

RoomId = Annotated[int, Path(ge=1)]


async def get_room_or_404(session: SessionDep, room_id: RoomId):
    room = await session.get(Room, room_id)
    if not room:
        raise ROOM_NOT_FOUND
    return room


RoomDep = Annotated[Room, Depends(get_room_or_404)]
