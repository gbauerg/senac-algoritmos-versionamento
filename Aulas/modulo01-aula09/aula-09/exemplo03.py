def antes_depois(n):
    anterior = n-1
    sucessor = n+1
    return anterior, sucessor


num = int(input("Qual o número? "))

r_anterior, r_sucessor = antes_depois(num)

print(f"O antecessor de {num} é {r_anterior} ")
print(f"O sucessor de {num} é {r_sucessor}")