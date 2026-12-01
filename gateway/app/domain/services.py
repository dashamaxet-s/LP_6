from app.domain.models import Item
from app.domain.ports import StoragePort


class GatewayService:
    def __init__(self, storage: StoragePort) -> None:
        self._storage = storage

    def create(self, item_id: str, name: str, description: str) -> Item:
        if not item_id or not name:
            raise ValueError("id and name must be non-empty")
        item = Item(id=item_id, name=name, description=description)
        return self._storage.save(item)

    def get(self, item_id: str) -> Item | None:
        if not item_id:
            raise ValueError("id must be non-empty")
        return self._storage.get(item_id)