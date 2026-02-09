import random

def calculate_digit(digits, weights):
    s = sum(int(d) * w for d, w in zip(digits, weights))
    r = 11 - (s % 11)
    return r if r < 10 else 0

def validate_cnpj(cnpj: str) -> bool:
    cnpj = ''.join(filter(str.isdigit, cnpj))
    if len(cnpj) != 14 or cnpj == cnpj[0] * 14:
        return False
        
    weights1 = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    weights2 = [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    
    d1 = calculate_digit(cnpj[:12], weights1)
    d2 = calculate_digit(cnpj[:12] + str(d1), weights2)
    
    return cnpj == f"{cnpj[:12]}{d1}{d2}"

def generate_cnpj(formatted: bool = False) -> str:
    root = [str(random.randint(0, 9)) for _ in range(8)]
    # Default wrapper to 0001
    base = root + ['0', '0', '0', '1']
    
    weights1 = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    d1 = calculate_digit(base, weights1)
    base.append(str(d1))
    
    weights2 = [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    d2 = calculate_digit(base, weights2)
    base.append(str(d2))
    
    cnpj = "".join(base)
    if formatted:
        return f"{cnpj[:2]}.{cnpj[2:5]}.{cnpj[5:8]}/{cnpj[8:12]}-{cnpj[12:]}"
    return cnpj
