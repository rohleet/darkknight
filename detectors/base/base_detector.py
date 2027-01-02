from abc import ABC, abstractmethod

from detector_input import DetectorInput
from detector_output import DetectorOutput

class BaseDetector :

    def __init__(self):
        pass

    @abstractmethod
    def analyze(input_data : DetectorInput) -> DetectorOutput :
        pass