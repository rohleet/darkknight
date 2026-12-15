from abc import ABC, abstractmethod

from backend.orchestration.input_context.context import InputContext

class BaseInputAdapter(ABC) :

    @abstractmethod
    def adapt(self,raw_input,source : str | None = None) -> InputContext :
        pass