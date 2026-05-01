print ("Aqui você pode Verificar se a diferença do número maior pelo menor ")

numero1 = int(input("Digite um número "))
numero2 = int(input("Digite um número "))

if (numero1>numero2):
    resultado = numero1-numero2
    print (f"A diferença do número maior pelo menor é {resultado}")
else: 
    resultado = numero2-numero1 
    print (f"A diferença do número maior pelo menor é {resultado}")
    
