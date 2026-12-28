from abc import ABC, abstractmethod
from typing import Any

from backend.input_processing.input_context.context import InputContext

class BaseInputAdapter(ABC) :

    @abstractmethod
    def adapt(self,raw_input : Any,source : str | None = None) -> InputContext :
        ...