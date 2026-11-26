#Dividindo a conta

conta1 = float(input("Digite quanto ficou a primeira conta: "))
conta2 = float(input("Digite quanto ficou a segunda conta: "))
numpessoas = int(input("Você irá dividir para quantas pessoas? "))

valorcontas = conta1 + conta2
valorporpessoa = valorcontas/numpessoas

print(f"A conta deu R${valorcontas:.2f}. O valor por pessoa é: R${valorporpessoa:.2f}.")
