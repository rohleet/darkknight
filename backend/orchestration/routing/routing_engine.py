from input_processing.input_context.context import InputContext
from routing_plan import RoutingPlan, DetectorRoute, InputRoute, PrimaryInputRoute, ArtifactRoute
from registry.detector_type import DetectorType
from registry.model_registry import ModelRegistry
from input_processing.input_context.primary_input_type import PrimaryInputType

class RoutingEngine :

    ARTIFACT_TYPE_MAPPING = {
        "urls": PrimaryInputType.URL,
        "email_addresses": PrimaryInputType.EMAIL,
        "domains": PrimaryInputType.DOMAIN,
        "qr_code_links": PrimaryInputType.URL,
    }

    def __init__(self, registry: ModelRegistry):
        self.registry = registry

    def route(self, context : InputContext) -> RoutingPlan:

        primary_input_type = context.primary_input.input_type
        artifacts = vars(context.primary_input.artifacts)

        routing_plan = RoutingPlan(
            analysis_id=context.analysis_metadata.analysis_id
        )

        available_model_inputs: list = [
            detector["metadata"].supported_input 
            for detector in self.registry._detectors
        ]

        input_types : list[PrimaryInputType]=[primary_input_type] + [
            input_type
            for attribute, input_type in self.ARTIFACT_TYPE_MAPPING.items()
            if getattr(context.primary_input.artifacts, attribute)
        ]

        return routing_plan