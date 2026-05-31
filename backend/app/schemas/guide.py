from datetime import datetime
from pydantic import BaseModel


class GuideBase(BaseModel):
    slug: str
    title_en: str
    title_zh: str
    category: str
    content_en: str
    content_zh: str
    excerpt_en: str | None = None
    excerpt_zh: str | None = None
    cover_image: str | None = None
    author: str = "Admin"
    is_published: bool = False


class GuideCreate(GuideBase):
    pass


class GuideUpdate(BaseModel):
    slug: str | None = None
    title_en: str | None = None
    title_zh: str | None = None
    category: str | None = None
    content_en: str | None = None
    content_zh: str | None = None
    excerpt_en: str | None = None
    excerpt_zh: str | None = None
    cover_image: str | None = None
    author: str | None = None
    is_published: bool | None = None


class GuideResponse(GuideBase):
    id: int
    published_at: datetime | None = None

    model_config = {"from_attributes": True}
