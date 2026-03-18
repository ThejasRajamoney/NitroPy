import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_item_crud(client: AsyncClient):
    # Register and login
    reg_response = await client.post(
        "/api/v1/auth/register",
        json={
            "email": "items@example.com",
            "password": "itempassword",
            "full_name": "Item User"
        }
    )
    token = reg_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    # Create item
    create_response = await client.post(
        "/api/v1/items/",
        headers=headers,
        json={
            "title": "Test Item",
            "description": "Interesting description",
            "tags": ["test", "fastapi"]
        }
    )
    assert create_response.status_code == 201
    item_id = create_response.json()["id"]
    
    # Get items
    get_response = await client.get("/api/v1/items/", headers=headers)
    assert get_response.status_code == 200
    assert len(get_response.json()) >= 1
    
    # Get specific item
    item_response = await client.get(f"/api/v1/items/{item_id}", headers=headers)
    assert item_response.status_code == 200
    assert item_response.json()["title"] == "Test Item"
    
    # Update item
    update_response = await client.put(
        f"/api/v1/items/{item_id}",
        headers=headers,
        json={"title": "Updated Item"}
    )
    assert update_response.status_code == 200
    assert update_response.json()["title"] == "Updated Item"
    
    # Delete item
    delete_response = await client.delete(f"/api/v1/items/{item_id}", headers=headers)
    assert delete_response.status_code == 204
    
    # Check if deleted
    final_get = await client.get(f"/api/v1/items/{item_id}", headers=headers)
    assert final_get.status_code == 404
