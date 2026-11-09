#Programa que agrega peliculas a una lista
#Ponerle nombre a mi lista
peliculas=[]
#Preguntar cuantas pelis
cantidadPelis=int(input("¿Cuantas peliculas vas a agregar? "))
#Valor inicial parav el while
i=0
#Mientras i sea menor a cantidad ejecutada
while i<cantidadPelis:
    #Preguntar peliculas
    peli=input("Ingresa peli: ")
    #Agrega pelicula a la lista
    peliculas.append(peli)
    #Muestra la lista
    print("Peliculas")
    i=i+1
#Buscar una pelicula en la lista
#Preguntar la peli a buscar
peliBuscar=input("¿Que peli buscas? ")
if peliBuscar in peliculas:
    print("Si esta")
else:
    print("No esta pero dejame la agrego")
    peliculas.append(peliBuscar)
    print(peliculas)