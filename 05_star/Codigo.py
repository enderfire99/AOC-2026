Mapa = []
squares = 0

# Lectura Input
with open("input.txt") as f:
  for x in f:
    Mapa.append(list(x)[:-1])


# Desde esquina izquierda ves cuadrados solo si hay dos # en la linea
for y in range(len(Mapa)):
  for x in range(len(Mapa[y])):
    if Mapa[y][x] == "#":
      for pairX in range(x + 1,len(Mapa[y])):
        if Mapa[y][pairX] == "#" and y + (pairX - x) < 141:
          if Mapa[y + (pairX - x)][x] == "#" and Mapa[y + (pairX - x)][pairX] == "#":
            squares = squares + 1

print(squares)            
           
   


