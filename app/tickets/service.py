from sqlalchemy.orm import Session
from datetime import datetime
from fastapi import HTTPException

from app.tickets.models import Ticket
from app.tickets.schemas import (
    TicketCreate,
    TicketResponse,
    TicketStatus
)


def create_ticket(db: Session, data: TicketCreate) -> TicketResponse:
    ticket = Ticket(
        title=data.title,
        description=data.description,
        status=TicketStatus.open.value,
        created_at=datetime.utcnow()
    )

    db.add(ticket)
    db.commit()
    db.refresh(ticket)

    return TicketResponse(
        id=ticket.id,
        title=ticket.title,
        description=ticket.description,
        status=TicketStatus(ticket.status),
        created_at=ticket.created_at
    )


def list_tickets(db: Session):
    tickets = db.query(Ticket).all()

    return [
        TicketResponse(
            id=t.id,
            title=t.title,
            description=t.description,
            status=TicketStatus(t.status),
            created_at=t.created_at
        )
        for t in tickets
    ]


def update_ticket_status(
    db: Session,
    ticket_id: int,
    new_status: TicketStatus
):
    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()

    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket no encontrado")

    ticket.status = new_status.value
    db.commit()
    db.refresh(ticket)

    return TicketResponse(
        id=ticket.id,
        title=ticket.title,
        description=ticket.description,
        status=TicketStatus(ticket.status),
        created_at=ticket.created_at
    )
