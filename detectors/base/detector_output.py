from dataclasses import dataclass, field
from typing import Any

from .detector_status import DetectorStatus


@dataclass
class DetectorOutput:

    detector_name: str

    detector_version: str

    prediction: Any = None

    confidence: float | None = None

    risk_score: float | None = None

    metadata: dict[str, Any] = field(default_factory=dict)

    status: DetectorStatus = DetectorStatus.SUCCESS

    error: str | None = None

    def __post_init__(self):

        if self.confidence is not None:
            if not 0.0 <= self.confidence <= 1.0:
                raise ValueError("Confidence must be between 0 and 1")

        if self.risk_score is not None:
            if not 0.0 <= self.risk_score <= 1.0:
                raise ValueError("Risk score must be between 0 and 1")

        if self.status == DetectorStatus.FAILED and not self.error:
            raise ValueError("Failed detector output must contain an error")