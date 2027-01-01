from input_processing.input_context.context import InputContext
from routing_plan import RoutingPlan, DetectorRoute, PrimaryInputRoute, ArtifactRoute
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

        entry = self.registry.get_entry_for_input(primary_input_type)

        if entry is not None :
            routing_plan.primary_input = PrimaryInputRoute(
                input_type=primary_input_type,
                input_reference=context.primary_input,
                selected_detector=DetectorRoute(
                    detector_name=DetectorType(entry["metadata"].name),
                    detector_instance=entry["instance"])
            )
        else:
            raise ValueError(
                f"No compatible detector available for {primary_input_type}"
            )

        for attribute, values in artifacts.items():

            if isinstance(values, list):

                input_type = self.ARTIFACT_TYPE_MAPPING.get(attribute)

                if input_type is None:
                    continue

                entry = self.registry.get_entry_for_input(input_type)

                if entry is None :
                    raise ValueError(
                        f"No compatible detector available for {input_type}"
                    )

                selected_detector = DetectorRoute(
                    detector_name=DetectorType(entry["metadata"].name),
                    detector_instance=entry["instance"]
                )

                for value in values:
                    routing_plan.artifacts.append(
                        ArtifactRoute(
                            input_type=input_type,
                            input_reference=value,
                            selected_detector=selected_detector
                        )
                    )

            elif isinstance(values, dict):
                pass
                

        return routing_plan