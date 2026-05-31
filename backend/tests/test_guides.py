import pytest
from httpx import AsyncClient


@pytest.mark.anyio
async def test_create_and_get_guide(client: AsyncClient):
    payload = {
        "slug": "portfolio-tips-2026",
        "title_en": "Portfolio Tips 2026",
        "title_zh": "2026年 Portfolio 貼士",
        "category": "portfolio",
        "content_en": "## Tips\n- Keep it short",
        "content_zh": "## 貼士\n- 保持簡潔",
        "is_published": True,
    }
    resp = await client.post("/api/v1/guides", json=payload)
    assert resp.status_code == 201

    slug_resp = await client.get("/api/v1/guides/by-slug/portfolio-tips-2026")
    assert slug_resp.status_code == 200
    assert slug_resp.json()["title_en"] == "Portfolio Tips 2026"
