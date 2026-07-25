from fastapi import FastAPI
from app.config import settings
from app.routers import tally_router

app = FastAPI(
    title="OfficeAI Tally Integration Service",
    version="1.0.0",
    description="Microservice for bridging OfficeAI with TallyPrime via XML proxy."
)

# Include API Routers
app.include_router(tally_router.router)

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "tally-service",
        "tally_connector_target": settings.tally_connector_url
    }