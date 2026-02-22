from fastapi import FastAPI
from pydantic import BaseModel, constr
from app.services.open_cnpj_service import OpenCNPJService

open_cnpj_service = OpenCNPJService()


app = FastAPI(title="Bureau Information API", version="1.0")

# class BureauInfo(BaseModel):
#     cnpj: str =constr(min_length=14, max_length=14)
    

@app.get("/")
def health_check():
    # Placeholder function for health check
    return {"status": "healthy"}

@app.get("/bureaus/cnpj/{cnpj}")
async def get_bureau_info(cnpj: str):
    # Placeholder function to get bureau information based on cnpj
    response = open_cnpj_service.get_company_info(cnpj)
    print(type(response))
    return response