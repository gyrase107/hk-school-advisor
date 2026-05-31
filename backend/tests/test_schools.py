import pytest
from httpx import AsyncClient


@pytest.mark.anyio
async def test_create_school(client: AsyncClient):
    payload = {
        "name_en": "Test School",
        "name_zh": "測試學校",
        "level": "k1",
        "school_type": "private",
        "district": "沙田",
    }
    resp = await client.post("/api/v1/schools", json=payload)
    assert resp.status_code == 201
    data = resp.json()
    assert data["name_en"] == "Test School"
    assert data["name_zh"] == "測試學校"
    assert "id" in data


@pytest.mark.anyio
async def test_list_schools(client: AsyncClient):
    await client.post("/api/v1/schools", json={
        "name_en": "School A", "name_zh": "學校A",
        "level": "k1", "school_type": "private", "district": "沙田",
    })
    await client.post("/api/v1/schools", json={
        "name_en": "School B", "name_zh": "學校B",
        "level": "primary", "school_type": "dss", "district": "九龍城",
    })
    resp = await client.get("/api/v1/schools")
    assert resp.status_code == 200
    data = resp.json()
    assert len(data) == 2

    resp = await client.get("/api/v1/schools?level=k1")
    assert len(resp.json()) == 1


@pytest.mark.anyio
async def test_get_school_not_found(client: AsyncClient):
    resp = await client.get("/api/v1/schools/9999")
    assert resp.status_code == 404
