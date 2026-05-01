print ("Veja o modulo de um número e a multiplicação de -1  caso seja menor que zero ")

numero = int(input("Digite um número: "))

if numero<0:
    multiplicacao = numero*-1 
    modulo = numero%2
    print (f"O modulo deste número é {modulo}, e se multiplicado por -1 é {multiplicacao}")
else:
    modulo = numero%2 
    print(f"O modulo é {modulo}")
    
