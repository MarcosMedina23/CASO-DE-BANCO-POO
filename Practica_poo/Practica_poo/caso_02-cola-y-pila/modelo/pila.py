# modelo/pila.py
class Pila:

    def __init__(self):
        self._elementos = []

    def push(self, elemento):
        self._elementos.append(elemento)

    def pop(self):

        if not self.isEmpty():
            return self._elementos.pop()

    def top(self):

        if not self.isEmpty():
            return self._elementos[-1]

    def size(self):
        return len(self._elementos)

    def isEmpty(self):
        return len(self._elementos) == 0

    def reverse(self):

        nueva = Pila()

        for i in range(len(self._elementos)-1, -1, -1):
            nueva.push(self._elementos[i])

        return nueva

    # Extensión — Funcionalidad Adiciona

    def contiene(self, elemento):
        for item in self._elementos:
            if item == elemento:
                return True
        return False

    def copiar(self):
        nueva = Pila()
        for item in self._elementos:
            nueva.push(item)
        return nueva
    
    def pushAll(self, otraPila):
        for elemento in otraPila._elementos:
            self.push(elemento)

    def __str__(self):
        return f"Pila({self._elementos})"