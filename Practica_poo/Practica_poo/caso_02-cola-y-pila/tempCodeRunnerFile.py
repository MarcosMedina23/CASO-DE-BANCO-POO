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