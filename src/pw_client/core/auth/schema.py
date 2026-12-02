from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr


class User(BaseModel):
    model_config = ConfigDict(frozen=True)
    firstName: str
    lastName: str
    username: str | None = None
    email: EmailStr


class Token(BaseModel):
    model_config = ConfigDict(frozen=True)
    access_token: str
    refresh_token: str
    expires_in: datetime | None = None
    user: User


class RefreshToken(BaseModel):
    model_config = ConfigDict(frozen=True)
    access_token: str
    refresh_token: str
    expires_in: datetime | None = None
