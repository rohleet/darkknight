from dataclasses import dataclass, field
from datetime import datetime, timezone
from uuid import uuid4

from .analysis_status import AnalysisStatus

@dataclass
class AnalysisMetadata :

    analysis_id : str = field(
        default_factory=lambda: str(uuid4())
    )

    created_at : datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    # analysis_time : 
    status : AnalysisStatus = AnalysisStatus.PENDING
    
    source: str | None = None