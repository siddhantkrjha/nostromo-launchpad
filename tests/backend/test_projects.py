import anyio
import httpx
import pytest

API = "http://localhost:8000"

@pytest.mark.anyio
async def test_health_and_projects_list():
    async with httpx.AsyncClient(base_url=API) as client:
        r = await client.get("/healthz")
        assert r.status_code == 200
        r = await client.get("/api/projects/")
        assert r.status_code == 200
        assert isinstance(r.json(), list)
