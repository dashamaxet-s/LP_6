from typing import Protocol
from app.domain.models import Item


class StoragePort(Protocol):
    def save(self, item: Item) -> Item: ...
    def get(self, item_id: str) -> Item | None: ...