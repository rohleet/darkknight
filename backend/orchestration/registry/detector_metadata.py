from dataclasses import dataclass, field

@dataclass
class DetectorMetadata :

    name : str
    version : str

    supported_inputs : list[str] = field(default_factory=list)
    capabilities: list[str] = field(default_factory=list)

    enables: bool = True
    description: str = ""

