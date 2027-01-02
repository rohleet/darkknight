from dataclasses import dataclass, field
from typing import Any

from backend.input_processing.input_context.primary_input_type import PrimaryInputType

@dataclass
class DetectorInput :

    content : Any

    input_type: PrimaryInputType

    metadata: dict[str, Any] = field(default_factory=dict)

    context: dict[str, Any] = field(default_factory=dict)