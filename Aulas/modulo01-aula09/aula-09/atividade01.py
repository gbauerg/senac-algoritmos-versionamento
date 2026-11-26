def calcula_hr(d, q):
    calc = d/q
    print(f"A hora trabalhada custa R${calc:.2f}")

for i in range(3):
    diaria = float(input("Quanto custa sua diária? "))
    qnt = int(input("Quantas horas foram trabalhadas? "))
    calcula_hr(diaria, qnt)