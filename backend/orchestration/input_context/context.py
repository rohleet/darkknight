from dataclasses import dataclass, field

from .primary_input import PrimaryInput
from .analysis_metadata import AnalysisMetadata

@dataclass
class InputContext :

    primary_input : PrimaryInput

    analysis_metadata : AnalysisMetadata