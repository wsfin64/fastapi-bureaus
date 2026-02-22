import requests

class OpenCNPJRepository:
    def __init__(self):
        self.base_url = "https://publica.cnpj.ws/cnpj/"

    def get_company_info(self, cnpj):
        url = f"{self.base_url}{cnpj}"
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
        else:
            return None