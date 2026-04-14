from ..api_client import APIClient
from .interface import DataFetcher,Result
from ..request.interface import RequestSource
from ..response.interface import ResponseParser

class APIDataFetcher(DataFetcher):
    def __init__(self,
                 request_source: RequestSource,
                 response_parser: ResponseParser):
        self.request_source = request_source
        self.response_parser = response_parser
        self.api_client = APIClient()
    def fetch(self) -> list[Result]:
        params = self.request_source.get_params()
        response_data = self.api_client.get(self.request_source.get_url(), params=params)
        results = self.response_parser.parse(response_data)
        return results