#usuario manda num1 e num2
#escolhe divisao, multi, adicao, subtracao

def calc_adicao(a, b):
    return a + b

def calc_subtracao(a, b):
    return a - b

def calc_multi(a, b):
    return a * b

def calc_divisao(a, b):
    return a/b


n1 = int(input("Qual o primeiro número? "))
n2 = int(input("Qual o segundo número? "))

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