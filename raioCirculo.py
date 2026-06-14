import math 

print ("Selecione qual desses dados você possui para calcular o raio do circiulo ")
print(" ")
print ("1 - Diâmetro ")
print ("2 - Circurferência")
print ("3 - Área")
print (" ")
dado = int(input("Digite o número correspondente "))

match dado:
    case 1: 
        diametro = int(input("Digite o diâmetro "))
        resultado = diametro/2
        print ("O raio deste Círculo é: ", resultado) 
    case 2: 
        circuferencia = int(input("Digite a circuferência: "))
        resultado = circuferencia/(2*3.14)
        print ("O resultado da circuferencia é: ", resultado)
    case 3: 
        area = int(input("Digite o tamanho da área:  "))
        areav1 = area/3.14 
        areav2 = math.sqrt(areav1)
        print ("O resultado da operação é: ", areav2)
    
    case _: 
        print ("Numero invalido ")