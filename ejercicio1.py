#Analisis de codigo 
numeros = [1,2,3,4,5]
total = 0

""" for i in range(len(numeros)):
    total = total + numeros[i]
    
print(total) """

#preguntas:
#¿que hace el codigo?  --> una suma de numeros
#¿que problemas de estilo tiene?  --> es complejo de entender, ademas usa mas recursos para hacer una simple suma
#¿como podria mejorarse? --> podemos quitar la funcion len  y  solo recorrer la lista con un for each normal
# y no pierde su funcionalidad ademas podemos quitar   total = total + numeros[i]  y cambiarlo por total += i

for i in numeros:
     total += i
print(total)