import pytest

from app.domain.models import Item
from app.domain.services import GatewayService


class FakeStorage:
    def __init__(self) -> None:
        self._data: dict[str, Item] = {}

    def save(self, item: Item) -> Item:
        self._data[item.id] = item
        return item

    def get(self, item_id: str) -> Item | None:
        return self._data.get(item_id)


def test_gateway_create_ok() -> None:
    svc = GatewayService(FakeStorage())
    item = svc.create("1", "note", "hello")
    assert item.id == "1"


def test_gateway_create_empty_name_raises() -> None:
    svc = GatewayService(FakeStorage())
    with pytest.raises(ValueError):
        svc.create("1", "", "x")


def test_gateway_get_missing_returns_none() -> None:
    svc = GatewayService(FakeStorage())
    assert svc.get("nope") is None