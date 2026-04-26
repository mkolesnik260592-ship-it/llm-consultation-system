import pytest
from httpx import ASGITransport, AsyncClient
from app.main import app
from app.db.session import AsyncSessionLocal


@pytest.fixture
def anyio_backend():
    return "asyncio"


@pytest.mark.anyio
async def test_register():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        resp = await client.post("/auth/register", json={"email": "test@email.com", "password": "secret"})
        assert resp.status_code == 200
        data = resp.json()
        assert data["email"] == "test@email.com"
        assert data["role"] == "user"
        assert "id" in data


@pytest.mark.anyio
async def test_login():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        await client.post("/auth/register", json={"email": "login@email.com", "password": "secret"})
        resp = await client.post("/auth/login", data={"username": "login@email.com", "password": "secret"})
        assert resp.status_code == 200
        data = resp.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"


@pytest.mark.anyio
async def test_me():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        await client.post("/auth/register", json={"email": "me@email.com", "password": "secret"})
        login_resp = await client.post("/auth/login", data={"username": "me@email.com", "password": "secret"})
        token = login_resp.json()["access_token"]
        resp = await client.get("/auth/me", headers={"Authorization": f"Bearer {token}"})
        assert resp.status_code == 200
        data = resp.json()
        assert data["email"] == "me@email.com"


@pytest.mark.anyio
async def test_register_duplicate():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        await client.post("/auth/register", json={"email": "dup@email.com", "password": "secret"})
        resp = await client.post("/auth/register", json={"email": "dup@email.com", "password": "secret"})
        assert resp.status_code == 409


@pytest.mark.anyio
async def test_login_invalid():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        await client.post("/auth/register", json={"email": "inv@email.com", "password": "secret"})
        resp = await client.post("/auth/login", data={"username": "inv@email.com", "password": "wrong"})
        assert resp.status_code == 401


@pytest.mark.anyio
async def test_me_no_token():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        resp = await client.get("/auth/me")
        assert resp.status_code == 401
