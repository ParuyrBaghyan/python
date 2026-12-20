from typing import Annotated
from fastapi import Path, Depends
from app.dependencies.db import SessionDep
from app.models.user import User
from app.errors import USER_NOT_FOUND

UserId = Annotated[int, Path(ge=1)]


async def get_user_or_404(session: SessionDep, user_id: UserId):
    user = await session.get(User, user_id)
    if not user:
        raise USER_NOT_FOUND
    return user


UserDep = Annotated[User, Depends(get_user_or_404)]
