from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import health, analysis
from app.core.config import settings


app = FastAPI(
    title=settings.APP_NAME,
    description="AI-powered phishing detection system",
    version="1.0.0",
    debug=settings.DEBUG
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.FRONTEND_ORIGINS,
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)


app.include_router(
    health.router,
    prefix="/api/v1",
    tags=["Health"]
)


app.include_router(
    analysis.router,
    prefix="/api/v1/analysis",
    tags=["Analysis"]
)


@app.get("/")
async def root():

    return {
        "message": "Dark Knight API is running",
        "status": "healthy"
    }