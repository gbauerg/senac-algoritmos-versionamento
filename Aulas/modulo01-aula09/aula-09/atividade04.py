def calc_multa(p):
    MAX = 100
    MULTA = 4
    if p > MAX:
        extra = p - MAX
        pg_multa = extra * MULTA
        return extra, pg_multa
    else:
        return 0, 0


peso_pescado = float(input("\nQual o peso em Kg pescado hoje? "))

extra, pg_multa = calc_multa(peso_pescado)

if extra > 0:
    print(f"Peso excedido em {extra}Kg. Deve pagar multa de R${pg_multa}")
else:
    print(f"O peso pescado está dentro do limite.")