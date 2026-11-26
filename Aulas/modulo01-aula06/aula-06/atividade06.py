resposta = "S"

while resposta == "S":
    salario_base = float(input("Qual o salário base? "))
    salario_final = float(salario_base*1.1)
    print(f"Seu salário a receber é R${salario_final:.2f}")
    resposta = input("Deseja continuar? [S/N]").upper()[0]