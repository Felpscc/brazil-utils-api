from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from utils import cpf, cnpj, cep

app = FastAPI(
    title="Brazil Utils API",
    description="A simple API for Brazilian data validation and generation (CPF, CNPJ, CEP).",
    version="1.0.0"
)

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Welcome to Brazil Utils API. Visit /docs for documentation."}

# --- CPF Endpoints ---
@app.get("/cpf/validate")
def validate_cpf_endpoint(cpf_input: str = Query(..., alias="cpf", description="CPF to validate")):
    is_valid = cpf.validate_cpf(cpf_input)
    return {
        "cpf": cpf_input,
        "valid": is_valid,
        "formatted": len(cpf_input) > 11 and ("." in cpf_input or "-" in cpf_input)
    }

@app.get("/cpf/generate")
def generate_cpf_endpoint(formatted: bool = Query(True, description="Return formatted CPF (xxx.xxx.xxx-xx)")):
    return {"cpf": cpf.generate_cpf(formatted=formatted)}

# --- CNPJ Endpoints ---
@app.get("/cnpj/validate")
def validate_cnpj_endpoint(cnpj_input: str = Query(..., alias="cnpj", description="CNPJ to validate")):
    is_valid = cnpj.validate_cnpj(cnpj_input)
    return {
        "cnpj": cnpj_input,
        "valid": is_valid,
        "formatted": len(cnpj_input) > 14 and ("." in cnpj_input or "-" in cnpj_input)
    }

@app.get("/cnpj/generate")
def generate_cnpj_endpoint(formatted: bool = Query(True, description="Return formatted CNPJ (xx.xxx.xxx/0001-xx)")):
    return {"cnpj": cnpj.generate_cnpj(formatted=formatted)}

# --- CEP Endpoints ---
@app.get("/cep/{cep_input}")
def get_address_endpoint(cep_input: str):
    address = cep.get_address(cep_input)
    if not address:
        raise HTTPException(status_code=404, detail="CEP not found or invalid")
    return address
