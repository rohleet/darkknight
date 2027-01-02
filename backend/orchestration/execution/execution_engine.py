from routing.routing_plan import RoutingPlan,PrimaryInputRoute, ArtifactRoute

from detectors.base.detector_input import DetectorInput
from detectors.base.detector_output import DetectorOutput



class ExecutionEngine :

    def __init__(self):
        pass

    def execute(self,routing_plan : RoutingPlan):

        results = {
            "primary_input": None,
            "artifacts": []
        }

        if routing_plan.primary_input is not None:
            results["primary_input"] = self._execute_route(
                routing_plan.primary_input
            )

        results["artifacts"] = [
            self._execute_route(route)
            for route in routing_plan.artifacts
        ]

        return results
        

    def _execute_route(self,route) :

        return route.selected_detector.detector_instance.analyze(
            self._build_detector_input(route)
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

