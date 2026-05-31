import pytest
from httpx import AsyncClient


@pytest.mark.anyio
@pytest.mark.usefixtures("db_session")
async def test_create_event(client: AsyncClient):
    school_resp = await client.post("/api/v1/schools", json={
        "name_en": "S", "name_zh": "S", "level": "k1",
        "school_type": "private", "district": "沙田",
    })
    school_id = school_resp.json()["id"]

    payload = {
        "school_id": school_id,
        "event_type": "open_day",
        "title_en": "Open Day",
        "title_zh": "開放日",
        "event_date": "2026-01-15",
    }
    resp = await client.post("/api/v1/timeline", json=payload)
    assert resp.status_code == 201
    assert resp.json()["title_en"] == "Open Day"
