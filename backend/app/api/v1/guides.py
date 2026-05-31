from collections.abc import Sequence
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.api.deps import get_db
from app.models.guide import Guide
from app.schemas.guide import GuideCreate, GuideResponse, GuideUpdate

router = APIRouter(prefix="/guides", tags=["guides"])


@router.get("", response_model=list[GuideResponse])
async def list_guides(
    category: str | None = Query(None),
    published: bool = Query(True),
    db: AsyncSession = Depends(get_db),
) -> Sequence[Guide]:
    stmt = select(Guide)
    if published:
        stmt = stmt.where(Guide.is_published == True)
    if category:
        stmt = stmt.where(Guide.category == category)
    stmt = stmt.order_by(Guide.published_at.desc().nullslast())
    result = await db.execute(stmt)
    return result.scalars().all()


@router.get("/by-slug/{slug}", response_model=GuideResponse)
async def get_guide_by_slug(slug: str, db: AsyncSession = Depends(get_db)) -> Guide:
    result = await db.execute(select(Guide).where(Guide.slug == slug))
    guide = result.scalar_one_or_none()
    if not guide:
        raise HTTPException(status_code=404, detail="Guide not found")
    return guide


@router.get("/{guide_id}", response_model=GuideResponse)
async def get_guide(guide_id: int, db: AsyncSession = Depends(get_db)) -> Guide:
    result = await db.execute(select(Guide).where(Guide.id == guide_id))
    guide = result.scalar_one_or_none()
    if not guide:
        raise HTTPException(status_code=404, detail="Guide not found")
    return guide


@router.post("", response_model=GuideResponse, status_code=201)
async def create_guide(data: GuideCreate, db: AsyncSession = Depends(get_db)) -> Guide:
    guide = Guide(**data.model_dump())
    db.add(guide)
    await db.commit()
    await db.refresh(guide)
    return guide


@router.put("/{guide_id}", response_model=GuideResponse)
async def update_guide(
    guide_id: int, data: GuideUpdate, db: AsyncSession = Depends(get_db)
) -> Guide:
    result = await db.execute(select(Guide).where(Guide.id == guide_id))
    guide = result.scalar_one_or_none()
    if not guide:
        raise HTTPException(status_code=404, detail="Guide not found")
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(guide, key, value)
    await db.commit()
    await db.refresh(guide)
    return guide


@router.delete("/{guide_id}", status_code=204)
async def delete_guide(guide_id: int, db: AsyncSession = Depends(get_db)) -> None:
    result = await db.execute(select(Guide).where(Guide.id == guide_id))
    guide = result.scalar_one_or_none()
    if not guide:
        raise HTTPException(status_code=404, detail="Guide not found")
    await db.delete(guide)
    await db.commit()
