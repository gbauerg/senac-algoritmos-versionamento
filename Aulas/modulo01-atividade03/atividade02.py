quantidade = int(input("Quantos candidatos? "))
candidatos = []

for i in range(quantidade):
    print(f"Candidato {i+1}")

    candidato = {}
    candidato["nome"] = input("Qual seu nome? ")
    candidato["idade"] = int(input("Qual sua idade? "))
    candidato["telefone"] = input("Qual seu telefone? ")
    candidato["email"] = input("Qual seu email? ")
    candidato["formacao"] = input("Qual sua formação acadêmica? ")

    candidatos.append(candidato)
    print(30*"=")

print("\nResultado")

for elemento in candidato:
    if elemento["idade"] >= 18:
        print(elemento["nome"])
        print(elemento["idade"])
        print(elemento["telefone"])
        print(elemento["email"])
        print(elemento["formacao"])
