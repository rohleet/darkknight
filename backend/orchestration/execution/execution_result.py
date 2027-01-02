from dataclasses import dataclass, field
from typing import Any

from detectors.base.detector_output import DetectorOutput


@dataclass
class ExecutionResult:

    analysis_id: Any

    primary_output : DetectorOutput | None = None

    artifacts_output : list[DetectorOutput] = field(default_factory=list)