import requests

class APIClient:
    def get(self, url, params=None):
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json()