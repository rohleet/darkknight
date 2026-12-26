from fastapi import APIRouter

from app.api.schemas.requests import (
    URLAnalysisRequest,
    EmailAnalysisRequest,
    TextAnalysisRequest
)
from app.api.schemas.responses import AnalysisResponse

router = APIRouter()


@router.post("/url", response_model=AnalysisResponse)
async def analyze_url(request: URLAnalysisRequest):
    pass


@router.post("/email", response_model=AnalysisResponse)
async def analyze_email(request: EmailAnalysisRequest):
    pass


@router.post("/text", response_model=AnalysisResponse)
async def analyze_text(request: TextAnalysisRequest):
    pass