from app.repositories.open_cnpj_repository import OpenCNPJRepository

class OpenCNPJService:
    def __init__(self):
        self.repository = OpenCNPJRepository()

    def get_company_info(self, cnpj):
        return self.repository.get_company_info(cnpj)