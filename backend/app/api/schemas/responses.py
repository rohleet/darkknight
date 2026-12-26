from datetime import datetime, timezone
from enum import Enum

from pydantic import BaseModel, Field

class RiskClassification(str, Enum):

    SAFE = "safe"
    SUSPICIOUS = "suspicious"
    HIGH_RISK = "high_risk"
    PHISHING = "phishing"

class AnalysisResponse(BaseModel):

    analysis_id: str

    status: str = "completed"

    risk_score: float = Field(
        ge=0,
        le=100
    )

    classification: RiskClassification

    findings: list[str] = Field(default_factory=list)

    analyzed_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

