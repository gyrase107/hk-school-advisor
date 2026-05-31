from collections.abc import Sequence
from datetime import date
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.api.deps import get_db
from app.models.timeline import TimelineEvent
from app.schemas.timeline import TimelineEventCreate, TimelineEventResponse, TimelineEventUpdate

router = APIRouter(prefix="/timeline", tags=["timeline"])


@router.get("", response_model=list[TimelineEventResponse])
async def list_events(
    school_id: int | None = Query(None),
    event_type: str | None = Query(None),
    from_date: date | None = Query(None),
    to_date: date | None = Query(None),
    db: AsyncSession = Depends(get_db),
) -> Sequence[TimelineEvent]:
    stmt = select(TimelineEvent)
    if school_id:
        stmt = stmt.where(TimelineEvent.school_id == school_id)
    if event_type:
        stmt = stmt.where(TimelineEvent.event_type == event_type)
    if from_date:
        stmt = stmt.where(TimelineEvent.event_date >= from_date)
    if to_date:
        stmt = stmt.where(TimelineEvent.event_date <= to_date)
    stmt = stmt.order_by(TimelineEvent.event_date)
    result = await db.execute(stmt)
    return result.scalars().all()


@router.get("/{event_id}", response_model=TimelineEventResponse)
async def get_event(event_id: int, db: AsyncSession = Depends(get_db)) -> TimelineEvent:
    result = await db.execute(select(TimelineEvent).where(TimelineEvent.id == event_id))
    event = result.scalar_one_or_none()
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
    return event


@router.post("", response_model=TimelineEventResponse, status_code=201)
async def create_event(data: TimelineEventCreate, db: AsyncSession = Depends(get_db)) -> TimelineEvent:
    event = TimelineEvent(**data.model_dump())
    db.add(event)
    await db.commit()
    await db.refresh(event)
    return event


@router.put("/{event_id}", response_model=TimelineEventResponse)
async def update_event(
    event_id: int, data: TimelineEventUpdate, db: AsyncSession = Depends(get_db)
) -> TimelineEvent:
    result = await db.execute(select(TimelineEvent).where(TimelineEvent.id == event_id))
    event = result.scalar_one_or_none()
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(event, key, value)
    await db.commit()
    await db.refresh(event)
    return event


@router.delete("/{event_id}", status_code=204)
async def delete_event(event_id: int, db: AsyncSession = Depends(get_db)) -> None:
    result = await db.execute(select(TimelineEvent).where(TimelineEvent.id == event_id))
    event = result.scalar_one_or_none()
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
    await db.delete(event)
    await db.commit()
