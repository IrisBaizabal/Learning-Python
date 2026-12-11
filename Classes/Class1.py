# datos = input("Ingresa todos los datos").split()
# columnas = int(input("Ingresa el número de columnas: "))

# matriz = []

# for i in range(0, len(datos), columnas):
#     matriz.append(datos[i : i+ columnas])

# for fila in matriz:
#     print(" ".join(fila))

# lista = [[1,2,3], [4,5,6]]

datos = input("Ingresa todos los datos separados por espacios: ").split() # 1 2 3 = ['1', '2', '3']
filas = int(input("¿Cuántas filas?: "))
columnas = int(input("¿Cuántas columnas?: "))

matriz = [] #[ [4, 5, 7], [8, 2, 3], [2, 1, 5]]
indice = 0  

for i in range(filas): # 3 vueltas
  fila_actual = [] # [2, 1, 5]
  
  for j in range(columnas): # 3 vueltas [8]
    fila_actual.append(datos[indice]) 
    indice += 1 
  
  matriz.append(fila_actual)


print("Matriz:")
for fila in matriz: #3 [[1,2,3], [4,5,6], [7,8,9]]
  for elemento in fila: #[1,2,3] v1, [4,5,6] v2, [7,8,9] v3
    print(elemento, end=" ")
  print()  

