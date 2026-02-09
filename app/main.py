from fastapi import FastAPI
from app.health import router as health_router
from app.tickets.router import router  as ticket_router
from app.suma import router as suma_router
from app.core.database import engine, Base
Base.metadata.create_all(bind=engine)


app=FastAPI(
    title="Ticket APIs",
    version="1.0.0"
)

API_PREFIX = "/api/v1"


app.include_router(health_router, prefix=API_PREFIX)
app.include_router(ticket_router, prefix=API_PREFIX)
app.include_router(suma_router, prefix=API_PREFIX)
