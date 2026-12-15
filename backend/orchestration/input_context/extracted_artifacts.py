from dataclasses import dataclass, field
from typing import Any


@dataclass
class ExtractedArtifacts :

    urls : list[str] = field(default_factory=str)

    email_adresses : list[str] = field(default_factory=str)

    domains : list[str] = field(default_factory=str)

    qr_code_links: list[str] = field(default_factory=list)

    other_artifacts: dict[str, Any] = field(default_factory=dict)