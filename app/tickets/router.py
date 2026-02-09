from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.tickets.schemas import (
    TicketCreate,
    TicketResponse,
    TicketUpdateStatus
)
from app.tickets import service

router = APIRouter(
    prefix="/tickets",
    tags=["tickets"]
)

@router.post("/", response_model=TicketResponse)
def create_ticket(
    ticket: TicketCreate,
    db: Session = Depends(get_db)
):
    return service.create_ticket(db, ticket)


@router.get("/", response_model=List[TicketResponse])
def list_tickets(
    db: Session = Depends(get_db)
):
    return service.list_tickets(db)


@router.patch("/{ticket_id}/status", response_model=TicketResponse)
def change_ticket_status(
    ticket_id: int,
    data: TicketUpdateStatus,
    db: Session = Depends(get_db)
):
    return service.update_ticket_status(db, ticket_id, data.status)
