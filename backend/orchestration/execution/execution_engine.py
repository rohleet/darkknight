from routing.routing_plan import RoutingPlan

from detectors.base.base_detector import BaseDetector
from detectors.url.url_detector import UrlDetector
from detectors.email.email_detector import EmailDetector

from detectors.base.detector_input import DetectorInput
from detectors.base.detector_output import DetectorOutput

class ExecutionEngine :

    def __init__(self):
        pass

    def execute(route_plan : RoutingPlan):

        primary_input = route_plan.primary_input

        primary_input.selected_detector.detector_instance.analyze(
            DetectorInput(
                content=primary_input.input_reference.normalized_content,
                input_type=primary_input.input_type,
                metadata=primary_input.input_reference.metadata
            )
        )

        for plan in route_plan.artifacts :

            plan.selected_detector.detector_instance.analyze(
                DetectorInput(
                    content=plan.input_reference,
                    input_type=plan.input_type,
                    metadata=plan.input_reference.metadata
                )
            )

        pass