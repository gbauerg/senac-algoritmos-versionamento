dias = ["segunda", "terça", "quarta", "quinta", "sexta"]
# print(dias[0])

# for i in range(len(dias)):
#     print(dias[i])

for elemento in dias:
    if elemento == "quarta" or elemento == "segunda":
        print("Hoje tem aula")
    else:
        print("Hoje não tem aula")


for i, v in enumerate(dias):
    print(f"Posição {i}, dia {v}")
