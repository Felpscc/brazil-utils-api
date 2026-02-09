from fastapi.testclient import TestClient
from main import app
import sys

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to Brazil Utils API. Visit /docs for documentation."}
    print("Root endpoint: OK")

def test_cpf_generate_and_validate():
    # Generate
    response_gen = client.get("/cpf/generate?formatted=false")
    assert response_gen.status_code == 200
    cpf = response_gen.json()["cpf"]
    assert len(cpf) == 11
    print(f"Generated CPF: {cpf}")

    # Validate
    response_val = client.get(f"/cpf/validate?cpf={cpf}")
    assert response_val.status_code == 200
    assert response_val.json()["valid"] == True
    print("CPF Generate & Validate: OK")

def test_cnpj_generate_and_validate():
    # Generate
    response_gen = client.get("/cnpj/generate?formatted=true")
    assert response_gen.status_code == 200
    cnpj = response_gen.json()["cnpj"]
    assert len(cnpj) == 18 # with formatting
    print(f"Generated CNPJ: {cnpj}")

    # Validate - needs URL encoding if doing manually, but requests/httpx handles params better if not formatted in f-string
    # But here we are using simple f-string URL. 
    # Since formatted CNPJ contains '/', and now we use query param, it should be safe in URL path?
    # No, it's a query param now: ?cnpj=...
    # The '/' in query param value is allowed but might need encoding? 
    # httpx/TestClient handles full url provided.
    
    import urllib.parse
    encoded_cnpj = urllib.parse.quote(cnpj)
    response_val = client.get(f"/cnpj/validate?cnpj={encoded_cnpj}")
    
    assert response_val.status_code == 200
    assert response_val.json()["valid"] == True
    print("CNPJ Generate & Validate: OK")

def test_cep_lookup():
    # Famous CEP: MASP
    cep = "01310100" 
    response = client.get(f"/cep/{cep}")
    if response.status_code == 200:
        data = response.json()
        assert data["cep"] == "01310-100"
        assert "Paulista" in data["logradouro"]
        print("CEP Lookup (MASP): OK")
    else:
        print("CEP Lookup failed (External API might be down or rate limited)")

if __name__ == "__main__":
    try:
        test_root()
        test_cpf_generate_and_validate()
        test_cnpj_generate_and_validate()
        test_cep_lookup()
        print("\nALL TESTS PASSED!")
    except AssertionError as e:
        print(f"\nTEST FAILED: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\nAN ERROR OCCURRED: {e}")
        sys.exit(1)
