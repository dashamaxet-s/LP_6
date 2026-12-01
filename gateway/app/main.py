import logging

from fastapi import FastAPI

from app.api.routes import router
from app.clients.storage_client import HttpStorageClient
from app.config import settings
from app.domain.services import GatewayService

logging.basicConfig(level=settings.log_level.upper())
logger = logging.getLogger("gateway")

app = FastAPI(title="gateway")

storage_client = HttpStorageClient(settings.storage_url, settings.storage_timeout)
app.state.gateway_service = GatewayService(storage_client)
logger.info("gateway started on port %s -> %s", settings.gateway_port, settings.storage_url)

app.include_router(router)