from .api_data_fetcher import APIDataFetcher
from ..response.response_parser import GDELTResponseParser
from ..request.request_source import GDELTRequestSource

class GDELTNewsFetcher(APIDataFetcher):
    def __init__(self,keywords=None):
        self.request_source = GDELTRequestSource(keywords=keywords)
        self.response_parser = GDELTResponseParser()
        super().__init__(self.request_source, self.response_parser)