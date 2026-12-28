from backend.input_processing.adapters.base_adapter import BaseInputAdapter
from backend.input_processing.input_context.context import InputContext
from backend.input_processing.input_context.primary_input import PrimaryInput
from backend.input_processing.input_context.primary_input_type import PrimaryInputType
from backend.input_processing.input_context.analysis_metadata import AnalysisMetadata

from .email_input import EmailInput
from .email_parser import EmailParser

class EmailAdapter(BaseInputAdapter) :

    def adapt(self, raw_input, source = None):

        



        return super().adapt(raw_input, source)