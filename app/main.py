from fastapi import FastAPI

from app.routers.health import router as health_router
from app.routers.inquiries import router as inquiry_router

app = FastAPI(
    title="Hospitality Sales Automation API",
    version="1.0.0",
    description="AI-assisted inquiry qualification for hotels and guesthouses.",
)

app.include_router(health_router)
app.include_router(inquiry_router)
