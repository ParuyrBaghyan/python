from contextlib import asynccontextmanager

from fastapi import FastAPI, statusll

from database import create_db_and_tables
from models import UserResponse


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield


app = FastAPI(lifespan=lifespan)
