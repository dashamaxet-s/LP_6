from fastapi import APIRouter, HTTPException, Request

from app.api.schemas import ItemCreate, ItemResponse
from app.domain.services import ItemService

router = APIRouter()


def _get_service(request: Request) -> ItemService:
    return request.app.state.item_service


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@router.post("/items", response_model=ItemResponse)
def create_item(payload: ItemCreate, request: Request) -> ItemResponse:
    service = _get_service(request)
    try:
        item = service.create(payload.id, payload.name, payload.description)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return ItemResponse(id=item.id, name=item.name, description=item.description)


@router.get("/items/{item_id}", response_model=ItemResponse)
def get_item(item_id: str, request: Request) -> ItemResponse:
    service = _get_service(request)
    try:
        item = service.get(item_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    if item is None:
        raise HTTPException(status_code=404, detail="item not found")
    return ItemResponse(id=item.id, name=item.name, description=item.description)