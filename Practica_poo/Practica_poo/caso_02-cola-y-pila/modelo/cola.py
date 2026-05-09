# modelo/cola.py

class Cola:

    def __init__(self):
        self._elementos = []

    def push(self, elemento):
        self._elementos.append(elemento)

    def pop(self):

        if not self.isEmpty():
            return self._elementos.pop(0)

    def top(self):

        if not self.isEmpty():
            return self._elementos[0]

    def size(self):
        return len(self._elementos)

    def isEmpty(self):
        return len(self._elementos) == 0


# Extensión — Funcionalidad Adicional
    
    def contiene(self, elemento):
        for item in self._elementos:
            if item == elemento:
                return True
        return False

    def copiar(self):
        nueva = Cola()
        for item in self._elementos:
            nueva.push(item)
        return nueva
    
    def pushAll(self, otraCola):
        for elemento in otraCola._elementos:
            self.push(elemento)

    def __str__(self):
        return f"Cola({self._elementos})"