from abc import ABC, abstractmethod, dataclass

@dataclass
class SearchResult:
    title: str
    url: str

class ScrapingSource(ABC):
    @abstractmethod
    def Url(self,keyword:str) -> str:
        pass
    @abstractmethod
    def Parse(self,html:str) -> list[SearchResult]:
        pass
