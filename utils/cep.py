import requests

def get_address(cep: str):
    cep = ''.join(filter(str.isdigit, cep))
    if len(cep) != 8:
        return None
        
    # Using ViaCEP as a free underlying service
    try:
        response = requests.get(f"https://viacep.com.br/ws/{cep}/json/", timeout=5)
        if response.status_code == 200:
            data = response.json()
            if "erro" in data:
                return None
            return {
                "cep": data.get("cep"),
                "logradouro": data.get("logradouro"),
                "complemento": data.get("complemento"),
                "bairro": data.get("bairro"),
                "localidade": data.get("localidade"),
                "uf": data.get("uf"),
            }
    except Exception:
        return None
    return None
