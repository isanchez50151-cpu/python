animales = [ "gato", "perro", "loro", "cocodrilo"]
numeros = [52, 16, 14, 72]

# Recorriendo la lista animales
for animal in animales:
    print(f'Ahora la variable animal es igual a: {animal}')

for numero in numeros:
    resultado = numero * 10
    print(f'numero x10: {resultado}')
    
for numero,animal in zip(animales,numeros):
    print(f'recorriendo lista 1:{numeros}')
    print(f'recorriendo lista 2:{animales}')
    
# Forma no óptima de recorrer una lista con su índice
for num in range(len(numeros)):
    print(numeros[num])

# Forma correcta de recorrer una lista con su índice
for num in enumerate(numeros):
    indice = num[0]
    valor = num[1]
    print(f"el indice es: {indice} y el valor es: {valor}")
  
  
#Sirve para iterar lsita, tuplas y conjuntos por igual

suma = 0
for i in range(1, 11):
    suma += i
print("La suma es:", suma)


#palabra = 'python'
 
#for letras in Palabra:
 #print(letras)
 
#for i in range(0,21,2):
 #print(i)

#palabra = "computadora"
#contador = 0
#for letra in palabra:
  #  if letra in "aeiou":
 #       contador += 1a
#print("Cantidad de vocales:", contador)aaaaaa

contador = 0
while contador > 5 :
 print(contador)
contador += 1

contador = 0


while True:

    print(contador)
    contador += 1


    if contador == 5:
        break
for i in range(10):

    if i % 3 == 0:
        continue
    print(i)