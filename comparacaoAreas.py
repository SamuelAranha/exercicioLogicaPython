print("Vamos comparar as áreas de um quadrado e um circulo")
print ("Mas primeiro vamos precisar descobrir as áreas deles, né?")


lado = float(input("Digite o tamanho do lado do quadrado:  "))
raio = float(input("Digite o raio da circurferência: "))

areaQuadrado = lado**2 
areaCirculo = 3.14*raio**2 

if areaQuadrado>areaCirculo: 
    print ("Area quadrado: ", areaQuadrado)
    print ("Area do círculo: ", areaCirculo)
    print ("Portanto a maior área é a do quadrado")
    
else: 
    print ("Area quadrado: ", areaQuadrado)
    print ("Area do círculo: ", areaCirculo)
    print ("Portanto a maior área é a do círculo ")
    
