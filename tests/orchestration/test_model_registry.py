from backend.orchestration.registry.model_registry import model_registry_class
from backend.orchestration.registry.detector_metadata import DetectorMetadata

# # List registered detectors
# for detector in registry.list_detectors():
#     print(detector.name, detector.version)

# # Retrieve a detector
# url_detector = registry.get("url_detector")

# # Disable a detector
# registry.disable("url_detector")

# # Check its status
# print(registry.get_metadata("url_detector").enabled)

# # Re-enable it
# registry.enable("url_detector")