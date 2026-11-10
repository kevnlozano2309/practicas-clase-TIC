numPares=[]
i=0
while i<10:
    num=int(input("Ingresa un numero: "))
    numPares.append(num)
    i=i+1
print("Numeros pares: ")
for num in numPares:
    if num %2==0:
        print(num)