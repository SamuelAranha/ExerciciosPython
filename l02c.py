# O objetivo é ler quatro notas de  alunos verificar se ele passou ou não e exibir o resultado 

media1 = float(input("Digite a média do primeiro bimestre do aluno ")) 
media2 = float(input("Digite a média do primeiro bimestre do aluno ")) 
media3 = float(input("Digite a média do primeiro bimestre do aluno ")) 
media4 = float(input("Digite a média do primeiro bimestre do aluno ")) 

mediaFinal = media1+media2+media3+media4/4 

if mediaFinal>=5:
    print("Aluno aprovado ")
else:
    print ("Aluno reprovado")
    1