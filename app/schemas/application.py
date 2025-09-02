from pydantic import BaseModel, Field


class ApplicationCreate(BaseModel):
    proposal: str
    price_offer: int
