from utils.cnpj import generate_cnpj, validate_cnpj, calculate_digit

# Debug function
def debug_cnpj_logic():
    print("--- Debugging ---")
    
    # 1. Generate a raw CNPJ wrapper check
    # Let's manually run the generation logic and print steps
    import random
    root = [str(random.randint(0, 9)) for _ in range(8)]
    base = root + ['0', '0', '0', '1']
    print(f"Base: {base}")
    
    weights1 = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    d1 = calculate_digit(base, weights1)
    print(f"D1 calculated: {d1}")
    base.append(str(d1))
    
    weights2 = [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    d2 = calculate_digit(base, weights2)
    print(f"D2 calculated: {d2}")
    base.append(str(d2))
    
    generated = "".join(base)
    print(f"Generated raw: {generated}")
    
    # 2. Validate it
    is_valid = validate_cnpj(generated)
    print(f"Is valid? {is_valid}")
    
    if not is_valid:
        print("Validation failing detail:")
        cnpj_val = generated
        d1_val = calculate_digit(cnpj_val[:12], weights1)
        print(f"Validation D1: {d1_val} (Expected {cnpj_val[12]})")
        
        d2_val = calculate_digit(cnpj_val[:12] + str(d1_val), weights2)
        print(f"Validation D2: {d2_val} (Expected {cnpj_val[13]})")

    # 3. Test generate function directly
    gen_func = generate_cnpj(formatted=False)
    print(f"Func Generated: {gen_func}")
    print(f"Func Valid? {validate_cnpj(gen_func)}")

if __name__ == "__main__":
    debug_cnpj_logic()
