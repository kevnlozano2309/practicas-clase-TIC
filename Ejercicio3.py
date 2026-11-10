numeros=[]
resultados=[]
i=0
while i<5:
    num=int(input("Ingresa un numero: "))
    numeros.append(num)
    i=i+1
multiplicador=int(input("¿Por cuanto deseas multiplicar? "))

for num in numeros:
    resultado=num*multiplicador
    resultados.append(resultado)

print("Numeros originales: ", numeros)
print("Resultados: ", resultados)

numBuscar=input("¿Que numero buscas? ")
if numBuscar in numeros:
    print("Si esta")
else:
    print("No esta ese numero")
    numeros.append(numBuscar)
    print(numeros)