# contador = 0
# while contador < 5:
#     print("Python")
#     contador = contador + 1

# contador = 0
# while contador < 5:
#     contador = contador + 1
#     print(contador)

resposta = "S"
while resposta == "S":
    num = float(input("Informe um valor: "))
    print(f"20% de {num} é {num*0.2:.2f}")

    resposta = input("Você quer continuar? Digite [S/N] ").upper()[0]