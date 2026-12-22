from pwdlib import PasswordHash
import jwt
from datetime import UTC, timedelta, datetime

from setting import settings

password_hash = PasswordHash.recommended()

DUMMY_HASH = password_hash.hash("dummy-password-for-timing-attack-prevention")
ACCESS_TOKEN_ALGORITHM = "HS256"
ACCESS_TOKEN_EXP_TIME_IN_MINUTES = 10


def hash_password(plain_password: str) -> str:
    return password_hash.hash(plain_password)


def verify_password(plain_password: str, hashed_password) -> bool:
    return password_hash.verify(plain_password, hashed_password)


def create_access_token(data: dict, expires_delta: timedelta | None = None) -> str:
    now = datetime.now(UTC)

    if expires_delta:
        expiration_date = now + expires_delta
    else:
        expiration_date = now + timedelta(minutes=ACCESS_TOKEN_EXP_TIME_IN_MINUTES)

    payload = {**data, "iat": now, "exp": expiration_date}
    return jwt.encode(
        payload=payload, key=settings.JWT_SECRET_KEY, algorithm=ACCESS_TOKEN_ALGORITHM
    )


def decode_access_token(token: str) -> dict | None:
    try:
        payload = jwt.decode(
            token, key=settings.JWT_SECRET_KEY, algorithms=[ACCESS_TOKEN_ALGORITHM]
        )
        return payload
    except jwt.PyJWTError:
        return None
