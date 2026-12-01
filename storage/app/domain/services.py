from app.domain.models import Item
from app.domain.ports import ItemRepository


class ItemService:
    def __init__(self, repo: ItemRepository) -> None:
        self._repo = repo

    def create(self, item_id: str, name: str, description: str) -> Item:
        if not item_id or not name:
            raise ValueError("id and name must be non-empty")
        item = Item(id=item_id, name=name, description=description)
        self._repo.save(item)
        return item

    def get(self, item_id: str) -> Item | None:
        if not item_id:
            raise ValueError("id must be non-empty")
        return self._repo.get(item_id)