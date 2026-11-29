from .detector_metadata import detector_metadata

class model_registry_class :

    def __init__(self):

        self._detectors = {}

    def register(self, detector, metadata: detector_metadata) : 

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

        if not detectors :
            raise ValueError("No detectors are registered in the registry")

        for name, metadata in self._detectors.items():

            if enabled_only and not metadata.enabled :
                continue

            detectors.append(metadata)

        if not detectors :
            raise ValueError("No detectors are registered in the registry")
            

    def get_metadata(self,name : str,code : int):

        if name in self._detectors :
            return self._detectors[name];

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

        self._detectors.__getitem__(name)["metadata"] = True;

    def disable(self, name : str, code : int) :
        if name not in self._detectors :
            raise KeyError(f"Detector '{name}' not found")

        self._detectors.__getitem__(name)["metadata"] = False;

    def exists(self,name : str, code : int):
        if name not in self._detectors :
            return False

        return True

