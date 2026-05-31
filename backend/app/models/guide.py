from sqlalchemy import Boolean, DateTime, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column
from app.core.database import Base


class Guide(Base):
    __tablename__ = "guide"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    slug: Mapped[str] = mapped_column(String(200), unique=True, nullable=False)
    title_en: Mapped[str] = mapped_column(String(200), nullable=False)
    title_zh: Mapped[str] = mapped_column(String(200), nullable=False)
    category: Mapped[str] = mapped_column(String(30), nullable=False)
    content_en: Mapped[str] = mapped_column(Text, nullable=False)
    content_zh: Mapped[str] = mapped_column(Text, nullable=False)
    excerpt_en: Mapped[str | None] = mapped_column(Text, nullable=True)
    excerpt_zh: Mapped[str | None] = mapped_column(Text, nullable=True)
    cover_image: Mapped[str | None] = mapped_column(String(300), nullable=True)
    author: Mapped[str] = mapped_column(String(100), default="Admin")
    is_published: Mapped[bool] = mapped_column(Boolean, default=False)
    published_at: Mapped[str | None] = mapped_column(DateTime(timezone=True), nullable=True)
