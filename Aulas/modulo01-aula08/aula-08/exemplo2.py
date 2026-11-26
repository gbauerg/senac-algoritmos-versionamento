pessoa = {}
print(pessoa)

pessoa["nome"] = input("Digite seu nome: ")
pessoa["ano_nascimento"] = int(input("Digite seu ano de nascimento: "))
pessoa["idade"] = 2026 - pessoa["ano_nascimento"]
print(pessoa)
print(pessoa["idade"])