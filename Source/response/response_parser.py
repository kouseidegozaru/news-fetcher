from .interface import ResponseParser
from ..fetch.interface import Result

class GDELTResponseParser(ResponseParser):
    def parse(self, data: dict) -> list[Result]:
        results = []
        for item in data.get("articles", []):
            result = Result()
            result.title = item.get("title", "")
            result.url = item.get("url", "")
            result.description = item.get("description", "")
            results.append(result)
        return results