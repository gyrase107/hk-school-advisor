from datetime import date
from pydantic import BaseModel


class SchoolBase(BaseModel):
    name_en: str
    name_zh: str
    level: str
    school_type: str
    district: str
    net: str | None = None
    tuition_min: int | None = None
    tuition_max: int | None = None
    address: str | None = None
    latitude: float | None = None
    longitude: float | None = None
    phone: str | None = None
    email: str | None = None
    website: str | None = None
    religion: str | None = None
    language: str | None = None
    through_train: bool = False
    feeder_school: str | None = None
    registration_start: date | None = None
    registration_end: date | None = None
    interview_start: date | None = None
    interview_end: date | None = None
    description_en: str | None = None
    description_zh: str | None = None
    tags: str | None = None


class SchoolCreate(SchoolBase):
    pass


class SchoolUpdate(BaseModel):
    name_en: str | None = None
    name_zh: str | None = None
    level: str | None = None
    school_type: str | None = None
    district: str | None = None
    net: str | None = None
    tuition_min: int | None = None
    tuition_max: int | None = None
    address: str | None = None
    latitude: float | None = None
    longitude: float | None = None
    phone: str | None = None
    email: str | None = None
    website: str | None = None
    religion: str | None = None
    language: str | None = None
    through_train: bool | None = None
    feeder_school: str | None = None
    registration_start: date | None = None
    registration_end: date | None = None
    interview_start: date | None = None
    interview_end: date | None = None
    description_en: str | None = None
    description_zh: str | None = None
    tags: str | None = None


class SchoolResponse(SchoolBase):
    id: int

    model_config = {"from_attributes": True}


class SchoolListParams(BaseModel):
    level: str | None = None
    district: str | None = None
    school_type: str | None = None
    q: str | None = None
