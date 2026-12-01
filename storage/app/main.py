import logging

from fastapi import FastAPI

from app.api.routes import router
from app.config import settings
from app.domain.services import ItemService
from app.storage.repository import PostgresItemRepository

logging.basicConfig(level=settings.log_level.upper())
logger = logging.getLogger("storage")

app = FastAPI(title="storage")


@app.on_event("startup")
def _startup() -> None:
    repo = PostgresItemRepository(dsn=settings.database_url, timeout=settings.db_timeout)
    app.state.item_service = ItemService(repo)
    logger.info("storage started on port %s", settings.storage_port)


app.include_router(router)