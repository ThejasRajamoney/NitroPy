import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_get_current_user_me(client: AsyncClient):
    # Register and login
    user_data = {
        "email": "me@example.com",
        "password": "mepassword",
        "full_name": "Me User"
    }
    reg_response = await client.post("/api/v1/auth/register", json=user_data)
    token = reg_response.json()["access_token"]
    
    # Get profile
    response = await client.get(
        "/api/v1/users/me",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == user_data["email"]
    assert data["full_name"] == user_data["full_name"]
    assert "id" in data
    assert "password" not in data

@pytest.mark.asyncio
async def test_update_user_me(client: AsyncClient):
    # Register and login
    reg_response = await client.post(
        "/api/v1/auth/register",
        json={
            "email": "update@example.com",
            "password": "updatepassword",
            "full_name": "Update User"
        }
    )
    token = reg_response.json()["access_token"]
    
    # Update profile
    response = await client.put(
        "/api/v1/users/me",
        headers={"Authorization": f"Bearer {token}"},
        json={"full_name": "Updated Name"}
    )
    assert response.status_code == 200
    assert response.json()["full_name"] == "Updated Name"
