from pydantic import BaseModel
from enum import Enum
from datetime import datetime
from typing import Optional


class TicketStatus(str, Enum):
    open = "open"
    in_progress = "in_progress"
    closed = "closed"


class TicketCreate(BaseModel):
    title: str
    description: Optional[str] = None


class TicketResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    status: TicketStatus
    created_at: datetime


# 👇 ESTA CLASE FALTABA
class TicketUpdateStatus(BaseModel):
    status: TicketStatus
