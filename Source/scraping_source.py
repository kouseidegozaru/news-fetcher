from .interface import ScrapingSource, SearchResult
from bs4 import BeautifulSoup

class YahooNewsTitlesScrapingSource(ScrapingSource):

    def Url(self,keyword:str) -> str:
        return f"https://news.yahoo.co.jp/search?p={keyword}&categories=it"
    
    def Parse(self,html:str) -> list[SearchResult]:
        soup = BeautifulSoup(html, "html.parser")
        results = []
        ol = soup.find("ol", class_="newsFeed_list")
        for li in ol.find_all("li" ):
            a = li.find("a")
            if a is None:
                continue
            title = a.text.strip()
            url = a["href"]
            results.append(SearchResult(title=title, url=url))
        return results