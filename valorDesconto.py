print ("Valor do desconto ")

produto = float (input("Coloque o valor do produto: "))
porcentual_desconto = float (input("Coloque o porcentual de desconto: "))


desconto = produto*porcentual_desconto/100
precoFinal = produto-desconto 

print ("O valor total com desconto é: ", precoFinal)

