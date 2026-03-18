from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.item import Item
from app.schemas.item import ItemCreate, ItemUpdate
from typing import List, Optional

async def create_item(db: AsyncSession, item_in: ItemCreate, owner_id: int) -> Item:
    """
    Creates a new item for a user.
    """
    db_item = Item(
        title=item_in.title,
        description=item_in.description,
        tags=item_in.tags,
        owner_id=owner_id
    )
    db.add(db_item)
    await db.commit()
    await db.refresh(db_item)
    return db_item

async def get_items(db: AsyncSession, owner_id: int, skip: int = 0, limit: int = 100) -> List[Item]:
    """
    Retrieves all items belonging to a user.
    """
    query = select(Item).where(Item.owner_id == owner_id).offset(skip).limit(limit)
    result = await db.execute(query)
    return result.scalars().all()

async def get_item(db: AsyncSession, item_id: int, owner_id: int) -> Optional[Item]:
    """
    Retrieves a single item by its ID.
    """
    query = select(Item).where(Item.id == item_id, Item.owner_id == owner_id)
    result = await db.execute(query)
    return result.scalar_one_or_none()

async def update_item(db: AsyncSession, item_id: int, owner_id: int, item_in: ItemUpdate) -> Optional[Item]:
    """
    Updates an item for the owner.
    """
    db_item = await get_item(db, item_id, owner_id)
    if not db_item:
        return None
    
    update_data = item_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_item, field, value)
    
    await db.commit()
    await db.refresh(db_item)
    return db_item

async def delete_item(db: AsyncSession, item_id: int, owner_id: int) -> bool:
    """
    Deletes an item for the owner.
    """
    db_item = await get_item(db, item_id, owner_id)
    if not db_item:
        return False
    
    await db.delete(db_item)
    await db.commit()
    return True
