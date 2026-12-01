import logging

import httpx

from app.domain.models import Item

logger = logging.getLogger("gateway.storage_client")


class StorageUnavailable(Exception):
    pass


class HttpStorageClient:
    def __init__(self, base_url: str, timeout: float) -> None:
        self._base_url = base_url.rstrip("/")
        self._timeout = timeout

    def save(self, item: Item) -> Item:
        try:
            with httpx.Client(timeout=self._timeout) as client:
                resp = client.post(
                    f"{self._base_url}/items",
                    json={"id": item.id, "name": item.name, "description": item.description},
                )
            resp.raise_for_status()
            data = resp.json()
            return Item(id=data["id"], name=data["name"], description=data["description"])
        except (httpx.HTTPError, ValueError) as exc:
            logger.error("storage save failed: %s", exc)
            raise StorageUnavailable(str(exc)) from exc

    def get(self, item_id: str) -> Item | None:
        try:
            with httpx.Client(timeout=self._timeout) as client:
                resp = client.get(f"{self._base_url}/items/{item_id}")
            if resp.status_code == 404:
                return None
            resp.raise_for_status()
            data = resp.json()
            return Item(id=data["id"], name=data["name"], description=data["description"])
        except (httpx.HTTPError, ValueError) as exc:
            logger.error("storage get failed: %s", exc)
            raise StorageUnavailable(str(exc)) from exc