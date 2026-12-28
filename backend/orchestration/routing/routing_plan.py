from dataclasses import dataclass, field
from uuid import uuid4
from typing import Any

from registry.detector_type import DetectorType
from input_processing.input_context.primary_input_type import PrimaryInputType


@dataclass
class DetectorRoute:

    detector_name: DetectorType
    detector_instance: Any

    capabilities: list[str] = field(default_factory=list)


@dataclass
class InputRoute:

    input_type: PrimaryInputType
    input_reference: Any

    selected_detectors: DetectorRoute | None = None


@dataclass
class PrimaryInputRoute(InputRoute):
    pass


@dataclass
class ArtifactRoute(InputRoute):
    pass


@dataclass
class RoutingPlan:

    analysis_id: str = field(default_factory=lambda: str(uuid4()))

    primary_input: PrimaryInputRoute | None = None

    artifacts: list[ArtifactRoute] = field(default_factory=list)

    routing_metadata: dict[str, Any] = field(default_factory=dict)