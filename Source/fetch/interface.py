from abc import ABC, abstractmethod

class Result():
    title: str
    url: str
    description: str

class DataFetcher(ABC):
    @abstractmethod
    def fetch(self) -> list[Result]:
        pass
