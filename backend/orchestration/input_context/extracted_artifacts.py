from dataclasses import dataclass, field
from typing import Any


@dataclass
class ExtractedArtifacts :

    urls : list[str] = field(default_factory=list)

    email_adresses : list[str] = field(default_factory=list)

    domains : list[str] = field(default_factory=list)

    qr_code_links: list[str] = field(default_factory=list)

    other_artifacts: dict[str, Any] = field(default_factory=dict)