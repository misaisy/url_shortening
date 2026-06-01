from pydantic import BaseModel, Field, HttpUrl
from datetime import datetime


class LinkCreate(BaseModel):
    original_url: HttpUrl
    custom_code: str | None = Field(default=None, min_length=4, max_length=16)
    ttl_seconds: int | None = Field(default=None, ge=60, le=86400)


class LinkResponse(BaseModel):
    original_url: str
    short_code: str
    created_at: datetime
    expires_at: datetime | None