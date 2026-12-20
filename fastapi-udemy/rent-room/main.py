from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends, Request
from fastapi.staticfiles import StaticFiles
from app.dependencies.db import create_db_and_tables
from app.routers import general, rooms, bookings, users

openapi_tags = [{"name": "rooms", "description": "Operations with rooms"}]


def log_request(request: Request):
    print(f"{request.method} / {request.url.path}")


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield


app = FastAPI(
    lifespan=lifespan,
    dependencies=[Depends(log_request)],
    title="Rent a Room API",
    description="Book a stay in a house or room",
    version="1.0.0",
    contact={"name": "Pro", "email": "test@gmail.com"},
    openapi_tags=openapi_tags,
)

app.include_router(general.router)
app.include_router(rooms.router)
app.include_router(bookings.router)
app.include_router(users.router)

app.mount("/assets/", StaticFiles(directory="assets"), name="assets")
