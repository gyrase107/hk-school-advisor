from datetime import date
from pydantic import BaseModel


class TimelineEventBase(BaseModel):
    school_id: int
    event_type: str
    title_en: str
    title_zh: str
    description_en: str | None = None
    description_zh: str | None = None
    event_date: date
    event_time: str | None = None
    is_edb: bool = False
    url: str | None = None


class TimelineEventCreate(TimelineEventBase):
    pass


class TimelineEventUpdate(BaseModel):
    school_id: int | None = None
    event_type: str | None = None
    title_en: str | None = None
    title_zh: str | None = None
    description_en: str | None = None
    description_zh: str | None = None
    event_date: date | None = None
    event_time: str | None = None
    is_edb: bool | None = None
    url: str | None = None


class TimelineEventResponse(TimelineEventBase):
    id: int

    model_config = {"from_attributes": True}
