import pytest

from app.domain.models import Item
from app.domain.services import ItemService


class FakeRepo:
    def __init__(self) -> None:
        self._data: dict[str, Item] = {}

    def save(self, item: Item) -> None:
        self._data[item.id] = item

    def get(self, item_id: str) -> Item | None:
        return self._data.get(item_id)


def test_create_item_ok() -> None:
    svc = ItemService(FakeRepo())
    item = svc.create("1", "note", "hello")
    assert item.id == "1"
    assert svc.get("1") == item


def test_create_item_empty_name_raises() -> None:
    svc = ItemService(FakeRepo())
    with pytest.raises(ValueError):
        svc.create("1", "", "x")


def test_get_missing_returns_none() -> None:
    svc = ItemService(FakeRepo())
    assert svc.get("nope") is None