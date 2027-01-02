from routing.routing_plan import RoutingPlan,PrimaryInputRoute, ArtifactRoute

from detectors.base.detector_input import DetectorInput
from detectors.base.detector_output import DetectorOutput
from detectors.base.detector_status import DetectorStatus

from execution_result import ExecutionResult

class ExecutionEngine :

    def __init__(self):
        pass

    def execute(self,routing_plan : RoutingPlan):

        result = ExecutionResult(analysis_id=routing_plan.analysis_id)

        if routing_plan.primary_input is not None:
            result.primary_output = self._execute_route(
                routing_plan.primary_input
            )

        result.artifacts_output = [
            self._execute_route(route)
            for route in routing_plan.artifacts
        ]

        return result
        

    def _execute_route(self,route) :

        try :
            output = route.selected_detector.detector_instance.analyze(
                self._build_detector_input(route)
            )

            if not isinstance(output, DetectorOutput):
                raise TypeError(
                    "Detector must return a DetectorOutput instance"
                )

            return output

        except Exception as error :
            return DetectorOutput(
                detector_name=route.selected_detector.detector_name.value,
                detector_version="unknown",
                status=DetectorStatus.FAILED,
                error=str(error)
            )


    def _build_detector_input(self,route) :

        if isinstance(route,PrimaryInputRoute) :

            return DetectorInput(
                content=route.input_reference.normalized_content,
                input_type=route.input_type,
                metadata=route.input_reference.metadata
            )

        return DetectorInput(
                content=route.input_reference,
                input_type=route.input_type,
            )

