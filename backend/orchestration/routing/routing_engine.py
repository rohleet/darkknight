from input_processing.input_context.context import InputContext
from routing_plan import RoutingPlan, DetectorRoute, InputRoute, PrimaryInputRoute, ArtifactRoute
from registry.detector_type import DetectorType
from registry.model_registry import ModelRegistry
from input_processing.input_context.primary_input_type import PrimaryInputType

class RoutingEngine :

    ARTIFACT_TYPE_MAPPING = {
        PrimaryInputType.URL: "urls",
        PrimaryInputType.EMAIL: "email_addresses",
        PrimaryInputType.DOMAIN: "domains",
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

        if primary_input_type in available_model_inputs:
            routing_plan.primary_input = PrimaryInputRoute(
                input_type=primary_input_type,
                input_reference=context.primary_input,
                selected_detector=DetectorRoute(detector_name=DetectorType(primary_input_type.value))
            )
        else:
            raise ValueError(
                f"No compatible detector available for {primary_input_type}"
            )

        for attribute, values in artifacts.items():

            if isinstance(values, list):
                for value in values:
                    if self.ARTIFACT_TYPE_MAPPING[attribute] in available_model_inputs :
                        routing_plan.artifacts.append(
                            ArtifactRoute(
                                input_type=self.ARTIFACT_TYPE_MAPPING[attribute],
                                input_reference=value,
                                selected_detector=DetectorRoute(detector_name=DetectorType(self.ARTIFACT_TYPE_MAPPING(attribute)))
                            ))
                    

            elif isinstance(values, dict):
                for key, value in values.items():
                    pass
                

        return routing_plan