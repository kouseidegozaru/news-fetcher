from abc import ABC, abstractmethod
import json
from Source.fetch.interface import Result

class ResponseParser(ABC):
    @abstractmethod
    def parse(self, data: json) -> list[Result]:
        pass

