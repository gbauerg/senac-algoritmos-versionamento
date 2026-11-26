#funcionario tem 2000 de salario e tem 500 de bonus. definir salario final

salario_base = float(input("Qual o salário base do funcionário? "))
bonus = float(input("Qual o valor do bônus desse funcionário? "))

salario_final = salario_base + bonus

print(f"Esse funcionário recebe R${salario_final:.2f} de salário ao total.")