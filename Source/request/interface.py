from abc import ABC, abstractmethod

class RequestSource(ABC):
    @abstractmethod
    def get_url(self) -> str:
        pass

    def get_params(self) -> dict:
        return {}