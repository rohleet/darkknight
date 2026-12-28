from dataclasses import dataclass, field

from backend.input_processing.input_context.primary_input_type import PrimaryInputType

@dataclass
class DetectorMetadata :

    name : str
    version : str

    supported_input : list[PrimaryInputType] = field(default_factory=list)
    capabilities: list[str] = field(default_factory=list)

    enabled: bool = True
    description: str = ""

