import pytest
from httpx import AsyncClient, ASGITransport
from faker import Faker
from task_11_1_app import app, db

fake = Faker()

@pytest.fixture
async def clear_db():
    db.clear()
    yield
    db.clear()

@pytest.mark.asyncio
async def test_create_user_async(clear_db):
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        username = fake.user_name()
        age = fake.random_int(min=18, max=80)
        response = await ac.post("/users", json={"username": username, "age": age})
        assert response.status_code == 201
        data = response.json()
        assert data["username"] == username
        assert data["age"] == age

@pytest.mark.asyncio
async def test_get_existing_user_async(clear_db):
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        create_resp = await ac.post("/users", json={"username": fake.name(), "age": 25})
        user_id = create_resp.json()["id"]
        get_resp = await ac.get(f"/users/{user_id}")
        assert get_resp.status_code == 200

@pytest.mark.asyncio
async def test_get_nonexistent_user_async(clear_db):
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.get("/users/99999")
        assert response.status_code == 404

@pytest.mark.asyncio
async def test_delete_user_async(clear_db):
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        create_resp = await ac.post("/users", json={"username": fake.name(), "age": 30})
        user_id = create_resp.json()["id"]
        del_resp = await ac.delete(f"/users/{user_id}")
        assert del_resp.status_code == 204
        get_resp = await ac.get(f"/users/{user_id}")
        assert get_resp.status_code == 404

@pytest.mark.asyncio
async def test_repeated_delete_async(clear_db):
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        create_resp = await ac.post("/users", json={"username": fake.name(), "age": 22})
        user_id = create_resp.json()["id"]
        await ac.delete(f"/users/{user_id}")
        second_del = await ac.delete(f"/users/{user_id}")
        assert second_del.status_code == 404