# Vamos a hacer una Linked list circular ya que estamos
class node:
  def __init__(self,data):
    self.back = None
    self.data = data
    self.next = None

# hacemos la Lista circular    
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

# Nodo Inicial
NodoActual = nodoR
NodoBusqueda = True 
Distancia = 0       

# Caminamos los nodos
for i in range(len(camino)):
  while NodoBusqueda == True:
    NodoActual = NodoActual.next
    Distancia = Distancia + 1

    if camino[i] == NodoActual.data:
      NodoBusqueda = False

  NodoBusqueda = True 

print(Distancia)
