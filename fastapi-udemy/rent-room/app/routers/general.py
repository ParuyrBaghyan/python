from typing import Annotated, Literal
from fastapi import (
    status,
    Response,
    Cookie,
    Header,
    APIRouter
)
from pydantic import BaseModel


router = APIRouter()


class AppCookies(BaseModel):
    theme: Literal["light", "dark"] = "dark"
    language: Literal["en", "ru", "am"] = "en"


class AppHeaders(BaseModel):
    user_agent: str | None = None


@router.get("/", status_code=status.HTTP_200_OK)
def root(
    app_cookies: Annotated[AppCookies, Cookie()],
    headers: Annotated[AppHeaders, Header()],
):
    greetings = {
        "en": "Welcom to rent room",
        "ru": "Dabro pojalovat",
        "am": "Bari galust",
    }
    greeting = greetings.get(app_cookies.language)

    return {"message": greeting, "user_agent": headers.user_agent}


@router.get("/preferences", status_code=status.HTTP_200_OK, tags=["preferences"])
def set_preferences(response: Response):
    app_cookies = AppCookies()
    response.set_cookie(key="theme", value=app_cookies.theme)
    response.set_cookie(key="language", value=app_cookies.language)
    return {"message": "Preferences updated"}
