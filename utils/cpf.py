import random

def calculate_digit(digits):
    s = 0
    p = len(digits) + 1
    for d in digits:
        s += int(d) * p
        p -= 1
    r = 11 - (s % 11)
    return r if r < 10 else 0

def validate_cpf(cpf: str) -> bool:
    cpf = ''.join(filter(str.isdigit, cpf))
    if len(cpf) != 11 or cpf == cpf[0] * 11:
        return False
    
    d1 = calculate_digit(cpf[:9])
    d2 = calculate_digit(cpf[:9] + str(d1))
    
    return cpf == f"{cpf[:9]}{d1}{d2}"

def generate_cpf(formatted: bool = False) -> str:
    digits = [str(random.randint(0, 9)) for _ in range(9)]
    d1 = calculate_digit(digits)
    digits.append(str(d1))
    d2 = calculate_digit(digits)
    digits.append(str(d2))
    
    cpf = "".join(digits)
    if formatted:
        return f"{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:]}"
    return cpf
