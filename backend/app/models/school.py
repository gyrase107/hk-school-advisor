from sqlalchemy import Boolean, Date, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column
from app.core.database import Base


class School(Base):
    __tablename__ = "school"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name_en: Mapped[str] = mapped_column(String(200), nullable=False)
    name_zh: Mapped[str] = mapped_column(String(200), nullable=False)

    level: Mapped[str] = mapped_column(String(20), nullable=False)
    school_type: Mapped[str] = mapped_column(String(20), nullable=False)
    district: Mapped[str] = mapped_column(String(50), nullable=False)
    net: Mapped[str | None] = mapped_column(String(10), nullable=True)

    tuition_min: Mapped[int | None] = mapped_column(Integer, nullable=True)
    tuition_max: Mapped[int | None] = mapped_column(Integer, nullable=True)

    address: Mapped[str | None] = mapped_column(String(300), nullable=True)
    latitude: Mapped[float | None] = mapped_column(nullable=True)
    longitude: Mapped[float | None] = mapped_column(nullable=True)

    phone: Mapped[str | None] = mapped_column(String(30), nullable=True)
    email: Mapped[str | None] = mapped_column(String(100), nullable=True)
    website: Mapped[str | None] = mapped_column(String(200), nullable=True)

    religion: Mapped[str | None] = mapped_column(String(50), nullable=True)
    language: Mapped[str | None] = mapped_column(String(100), nullable=True)

    through_train: Mapped[bool] = mapped_column(Boolean, default=False)
    feeder_school: Mapped[str | None] = mapped_column(String(200), nullable=True)

    registration_start: Mapped[str | None] = mapped_column(Date, nullable=True)
    registration_end: Mapped[str | None] = mapped_column(Date, nullable=True)
    interview_start: Mapped[str | None] = mapped_column(Date, nullable=True)
    interview_end: Mapped[str | None] = mapped_column(Date, nullable=True)

    description_en: Mapped[str | None] = mapped_column(Text, nullable=True)
    description_zh: Mapped[str | None] = mapped_column(Text, nullable=True)
    tags: Mapped[str | None] = mapped_column(Text, nullable=True)
