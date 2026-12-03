# Vamos a hacer una Linked list circular ya que estamos
class node:
  def __init__(self,data):
    self.back = None
    self.data = data
    self.next = None


nodoR = node("r")
nodoO = node("o")
nodoY = node("y")
nodoG = node("g")
nodoB = node("b")
nodoV = node("v")

nodoR.next = nodoO  
nodoO.next = nodoY
nodoY.next = nodoG  
nodoG.next = nodoB
nodoB.next = nodoV  
nodoV.next = nodoR

# Lectura Input
with open("input.txt") as f:
  camino = f.readline()

# Creo diccionario de Star 1 y agrego letras
d = {}

with open("input.txt") as f:
  camino = f.readline()

  for i in range(len(camino)):
    if d.get(camino[i]) == None:
        d[camino[i]] = 1
    else:
        d[camino[i]] = d[camino[i]] + 1

CaminoLejano = ""
NodoBusqueda = True 
NodoActual = nodoR
Orden = ["r","v","b","g","y","o"]
Distancia = 0

# Creo camino lejano
for letra in Orden:   
  if d.get(letra) != None:
    for i in range(d[letra]):
      CaminoLejano = CaminoLejano + letra 

for i in range(len(CaminoLejano)):
  while NodoBusqueda == True:
    NodoActual = NodoActual.next
    Distancia = Distancia + 1

    if CaminoLejano[i] == NodoActual.data:
      NodoBusqueda = False

  NodoBusqueda = True 

print(Distancia)

# Se puede hacer una version que sea solo con la cantidad de letras, alternativa pendiente
# Puramente algoritmicamente empezando con R 
