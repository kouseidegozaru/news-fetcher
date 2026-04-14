from .interface import RequestSource

class GDELTRequestSource(RequestSource):
    def __init__(self, keywords: list[str]):
        self._keywords = keywords

    def get_keyword(self) -> str:
        return " OR ".join(self._keywords)
    
    def get_url(self) -> str:
        return "https://api.gdeltproject.org/api/v2/doc/doc"

    def get_params(self) -> dict:
        query = self.get_keyword()
        return {
            "query": f"{query} sourcelang:Japanese",
            "mode": "artlist",          # 記事リスト形式
            "maxrecords": 10,
            "format": "json",
            "sort": "DateDesc",         # 新しい順
        }
    