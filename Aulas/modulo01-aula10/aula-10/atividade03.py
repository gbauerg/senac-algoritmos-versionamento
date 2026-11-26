try: 
    peso_pescado = float(input("\nQual o peso em Kg pescado hoje? "))

    def calc_multa(p):
        MAX = 100
        MULTA = 4
        if p > MAX:
            extra = p - MAX
            pg_multa = extra * MULTA
            return extra, pg_multa
        else:
            return 0, 0


    extra, pg_multa = calc_multa(peso_pescado)

except KeyboardInterrupt:
    print("\nPrograma finalizado pelo usuário")
    exit()

except (ValueError, TypeError):
    print("Digite apenas números.")

else:
    if extra > 0:
        print(f"Peso excedido em {extra}Kg. Deve pagar multa de R${pg_multa:.2f}")
    else:
        print(f"O peso pescado está dentro do limite.")

finally:
    print("\nOperação Finalizada.")