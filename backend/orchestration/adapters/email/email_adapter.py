from backend.orchestration.adapters.base_adapter import BaseInputAdapter
from backend.orchestration.input_context.context import InputContext
from backend.orchestration.input_context.primary_input import PrimaryInput
from backend.orchestration.input_context.primary_input_type import PrimaryInputType
from backend.orchestration.input_context.analysis_metadata import AnalysisMetadata

from .email_input import EmailInput
from .email_parser import EmailParser

class EmailAdapter(BaseInputAdapter) :

    def adapt(self, raw_input, source = None):

        



        return super().adapt(raw_input, source)