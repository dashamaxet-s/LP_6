from pydantic import BaseModel, Field


class ItemCreate(BaseModel):
    id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    description: str = ""


class ItemResponse(BaseModel):
    id: str
    name: str
    description: str