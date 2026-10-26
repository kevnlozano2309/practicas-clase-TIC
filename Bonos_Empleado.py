nombre=(input("¿Cual es tu nombre? "))
pago=float(input("¿Cuanto ganas x hora? "))
horas=int(input("¿Cuantas horas trabajaste? "))
sueldo=pago*horas   
if sueldo>=100 and sueldo<=300:
    print("Tu bono es +$500")
elif sueldo>300 and sueldo<=1500:
    print("Tu bono es +$1700")
elif sueldo>1500 and sueldo<=3000:
    print("Tu bono es +$3500")
elif sueldo>3000 and sueldo<=8000:
    print("Tu bono es +$8500")
elif sueldo>8000:
    print("Tu bono es +$10000")
else:
    print("NO valido")