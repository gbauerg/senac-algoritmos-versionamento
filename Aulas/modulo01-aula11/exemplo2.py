import random
import subprocess

def calcula_dobro(x):
    return x*2

def calcula_triplo(y):
    return y*3

def calcula_quadrado(z):
    return z**2

def calcula_metade(w):
    return w/2

# n = int(input("Informe o número: "))
subprocess.run("cls", shell=True)

n = random.randint(1, 10)
print(f"Número sorteado: {n}")

print("\nMenu de opções")
print(15*"=")
print('[1] - Dobro\n[2] - Triplo\n[3] - Quadrado\n[4] - Metade')
print(15*"=")
opcao = int(input("\nEscolha uma opção acima: "))

match opcao:
    case 1:
        # r = n*2
        r = calcula_dobro(n)
        operacao = "Dobro"

    case 2:
        # r = n*3
        r = calcula_triplo(n)
        operacao = "Triplo"

    case 3:
        # r = n**2
        r = calcula_quadrado(n)
        operacao = "Quadrado"

    case 4:
        r = calcula_metade(n)
        operacao = "Metade"

    case _:
        r = "Digite uma opção válida."

print(f"{operacao}: {r}")