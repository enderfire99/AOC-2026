Mapa = []
squares = 0

# Lectura Input
with open("input.txt") as f:
  for x in f:
    Mapa.append(list(x)[:-1])


# Desde esquina izquierda ves cuadrados solo si hay dos # en la linea
# Para contar arboles normales 

# Para los especiales vamos a tomar la esquine superior
# Y vamos a ir buscando otros puntos hacia abajo del punto
# primero un 3x1, luego 5x2, 6x3 .....
# Si encontramos un punto , chequea si el espejado existe, luego si el espejado del superior existe 
# Para esto fijate a cuanto esta de X e Y y duplicalo al reves des el punto superior


for y in range(len(Mapa)):
  for x in range(len(Mapa[y])):
    if Mapa[y][x] == "#":
      # Cuadrados Alineado
      for pairX in range(x + 1,len(Mapa[y])):        
        if Mapa[y][pairX] == "#" and y + (pairX - x) < len(Mapa):
          if Mapa[y + (pairX - x)][x] == "#" and Mapa[y + (pairX - x)][pairX] == "#":
            squares = squares + 1

      #Cuadrados no alineados
      for FindY in range(y+1, len(Mapa)):
        for FindX in range(x+1, len(Mapa[y])):
          if Mapa[FindY][FindX] == "#":            
            difX = FindX - x
            difY = FindY - y

            # Chequeo Dif Posible y Cuadrado 
            if x - difY >= 0 and FindY + difX < len(Mapa): 
              if Mapa[y + difX][x - difY] == "#" and Mapa[FindY + difX][FindX - difY] == "#":
                squares = squares + 1

print(squares)
       