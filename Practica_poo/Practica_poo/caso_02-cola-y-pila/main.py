# Ejemplo de uso de Pila

from modelo.pila import Pila
pila = Pila()
pila.push("A")
pila.push("B")
pila.push("C")

print(f"Pila inicial:     {pila}")
print(f"Tope (top):       {pila.top()}")
print(f"Extrae (pop):     {pila.pop()}")
print(f"Pila luego pop:   {pila}")
print(f"Tamaño (size):    {pila.size()}")
print(f"¿Vacía?:          {pila.isEmpty()}")

pila.push("D")
pila.push("E")

print(f"Pila antes de invertir:  {pila}")

invertida = pila.reverse()

print(f"Pila invertida:   {invertida}")


# EXTENSIÓN FUNCIONAL - PILA


print(f"¿Contiene B?:     {pila.contiene('B')}")
print(f"¿Contiene Z?:     {pila.contiene('Z')}")

copia_pila = pila.copiar()

print(f"Copia pila:       {copia_pila}")

print(f"Pop copia pila:   {copia_pila.pop()}")
print(f"Pop copia pila:   {copia_pila.pop()}")

print(f"Pila original:    {pila}")


# Ejemplo de uso de Cola
from modelo.cola import Cola
cola = Cola()

cola.push("A")
cola.push("B")
cola.push("C")

print(f"\nCola inicial:     {cola}")
print(f"Frente (top):     {cola.top()}")
print(f"Extrae (pop):     {cola.pop()}")
print(f"Cola luego pop:   {cola}")
print(f"Tamaño (size):    {cola.size()}")
print(f"¿Vacía?:          {cola.isEmpty()}")

# EXTENSIÓN FUNCIONAL - COLA

print(f"¿Contiene B?:     {cola.contiene('B')}")
print(f"¿Contiene Z?:     {cola.contiene('Z')}")

copia_cola = cola.copiar()

print(f"Copia cola:       {copia_cola}")

print(f"Pop copia cola:   {copia_cola.pop()}")
print(f"Pop copia cola:   {copia_cola.pop()}")

print(f"Cola original:    {cola}")