notas = int(input("Digite o valor da nota do aluno: "))
contador = 1
notaArmazen = notas

print("Deseja registrar mais uma nota?")
print("Digite 1 para sim")
print("Digite 2 para não")
continuar = int(input(""))

while continuar == 1:
    notas = int(input("Digite o valor da nota do aluno: "))
    contador += 1
    notaArmazen += notas

    print("Deseja registrar mais uma nota?")
    print("Digite 1 para sim")
    print("Digite 2 para não")
    continuar = int(input(""))

mediaFinal = notaArmazen / contador

print(f"A média final deste aluno é {mediaFinal}")