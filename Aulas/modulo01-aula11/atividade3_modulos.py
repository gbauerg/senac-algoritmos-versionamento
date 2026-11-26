import random
import subprocess
from modulos.operações_fundamentais import calc_adicao, calc_divisao, calc_subtracao, calc_multi

subprocess.run('cls', shell=True)

n1 = random.randint(1, 10)
n2 = random.randint(n1, 11)

print(n1)
print(n2)

print("\nMenu de opções")
print(15*"=")
print('[1] - Adição\n[2] - Subtração\n[3] - Multiplicação\n[4] - Divisão')
print(15*"=")
opcao = int(input("\nEscolha uma opção acima: "))

match opcao:
    case 1:
        operacao = "Adição:"
        r = calc_adicao(n1,n2)
    
    case 2:
        operacao = "Subtração:"
        r = calc_subtracao(n1,n2)
    
    case 3:
        operacao = "Multiplicação:"
        r = calc_multi(n1,n2)
    
    case 4:
        operacao = "Divisão:"
        r = calc_divisao(n1,n2)

    case _:
        operacao = "Escolha outra opção."
        r = ""

print(f"{operacao} {r}")