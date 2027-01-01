from .detector_metadata import DetectorMetadata
from input_processing.input_context.primary_input_type import PrimaryInputType
from detector_type import DetectorType

class ModelRegistry :

    def __init__(self):

        self._detectors = {}

    def register(self, detector, metadata: DetectorMetadata) : 

        if metadata.name in self._detectors:
            raise ValueError(
                f"Detector '{metadata.name}' is already registered"
            )

        self._detectors[metadata.name] = {
            "instance":detector,
            "metadata":metadata
        }

    def unregister(self, name) :
        if name not in self._detectors :
            raise ValueError(
                f"Detector '{name}' not found"
            )

        self._detectors.pop(name,None)


    def list_detectors(self,enabled_only=False) :

        detectors = [];

        for name, entry in self._detectors.items():

            if enabled_only and not entry["metadata"].enabled :
                continue

            detectors.append(entry)

        return detectors
            

    def get_metadata(self,name : str,code : int):

        if name in self._detectors :
            return self._detectors[name]["metadata"];

        raise ValueError(
            f"Detector '{name}' not found"
        )

    def get(self,name : str,code : int) :

        entry = self._detectors.get(name)

        if entry is None:
            raise KeyError(f"Detector '{name}' not found")

        if not entry["metadata"].enabled :
            raise RuntimeError(f"Detector '{name}' is not enabled")

        return entry["instance"]


    def enable(self, name : str, code : int) :

        if name not in self._detectors :
            raise KeyError(f"Detector '{name}' not found")

        self._detectors.__getitem__(name)["metadata"].enabled = True;

    def disable(self, name : str, code : int) :
        if name not in self._detectors :
            raise KeyError(f"Detector '{name}' not found")

        self._detectors.__getitem__(name)["metadata"].enabled = False;

    def exists(self,name : str, code : int):
        if name not in self._detectors :
            return False

        return True

    def get_entry_for_input(self, input_type: PrimaryInputType):
        for entry in self._detectors.values():

            metadata = entry["metadata"]

            if metadata.enabled and input_type in metadata.supported_inputs:
                return entry

        return None