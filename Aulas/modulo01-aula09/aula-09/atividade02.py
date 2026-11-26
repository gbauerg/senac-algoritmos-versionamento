def dobro(v):
    dobro = v*2
    return dobro


def triplo(s):
    triplo = s*3
    return triplo


def quadrado(m):
    quadrado = m**2
    return quadrado


num = float(input("Qual o número desejado: "))

resposta_dobro = dobro(num)
resposta_triplo = triplo(num)
resposta_quadrado = quadrado(num)

print(f"\nO dobro é: {resposta_dobro}")
print(f"O triplo é: {resposta_triplo}")
print(f"O quadrado é: {resposta_quadrado}")