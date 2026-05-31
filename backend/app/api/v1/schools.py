from collections.abc import Sequence
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import contains_eager
from app.api.deps import get_db
from app.models.school import School
from app.models.timeline import TimelineEvent
from app.schemas.school import SchoolCreate, SchoolResponse, SchoolUpdate

router = APIRouter(prefix="/schools", tags=["schools"])


@router.get("", response_model=list[SchoolResponse])
async def list_schools(
    level: str | None = Query(None),
    district: str | None = Query(None),
    school_type: str | None = Query(None),
    q: str | None = Query(None),
    db: AsyncSession = Depends(get_db),
) -> Sequence[School]:
    stmt = select(School)
    if level:
        stmt = stmt.where(School.level == level)
    if district:
        stmt = stmt.where(School.district == district)
    if school_type:
        stmt = stmt.where(School.school_type == school_type)
    if q:
        stmt = stmt.where(
            School.name_en.ilike(f"%{q}%") | School.name_zh.ilike(f"%{q}%")
        )
    result = await db.execute(stmt)
    return result.scalars().all()


@router.get("/{school_id}", response_model=SchoolResponse)
async def get_school(school_id: int, db: AsyncSession = Depends(get_db)) -> School:
    result = await db.execute(select(School).where(School.id == school_id))
    school = result.scalar_one_or_none()
    if not school:
        raise HTTPException(status_code=404, detail="School not found")
    return school


@router.post("", response_model=SchoolResponse, status_code=201)
async def create_school(data: SchoolCreate, db: AsyncSession = Depends(get_db)) -> School:
    school = School(**data.model_dump())
    db.add(school)
    await db.commit()
    await db.refresh(school)
    return school


@router.put("/{school_id}", response_model=SchoolResponse)
async def update_school(
    school_id: int, data: SchoolUpdate, db: AsyncSession = Depends(get_db)
) -> School:
    result = await db.execute(select(School).where(School.id == school_id))
    school = result.scalar_one_or_none()
    if not school:
        raise HTTPException(status_code=404, detail="School not found")
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(school, key, value)
    await db.commit()
    await db.refresh(school)
    return school


@router.delete("/{school_id}", status_code=204)
async def delete_school(school_id: int, db: AsyncSession = Depends(get_db)) -> None:
    result = await db.execute(select(School).where(School.id == school_id))
    school = result.scalar_one_or_none()
    if not school:
        raise HTTPException(status_code=404, detail="School not found")
    await db.delete(school)
    await db.commit()
