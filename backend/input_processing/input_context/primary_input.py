from dataclasses import dataclass, field
from typing import Any
from .extracted_artifacts import ExtractedArtifacts
from .primary_input_type import PrimaryInputType


@dataclass
class PrimaryInput :

    original_content : Any

    normalized_content: Any = None

    metadata: dict[str, Any] = field(default_factory=dict)

    artifacts: ExtractedArtifacts = field(
        default_factory=ExtractedArtifacts
    )

    input_type: PrimaryInputType = PrimaryInputType.UNDEFINED