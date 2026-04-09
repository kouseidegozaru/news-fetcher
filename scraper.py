import requests
from .Source.interface import ScrapingSource

class Scraper():
    def __init__(self,source:ScrapingSource):
        self.source = source

    def Search(self,keyword:str):
        url = self.source.Url(keyword)
        response = requests.get(url)
        if response.status_code != 200:
            raise Exception(f"Failed to fetch {url}")
        html = response.text
        return self.source.Parse(html)
