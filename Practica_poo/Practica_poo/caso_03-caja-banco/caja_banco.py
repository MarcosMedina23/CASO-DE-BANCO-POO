# caja_banco.py

from modelo.cola import Cola

class CajaBanco:
    def __init__(self):
        self._cola = Cola()

    def agregar_persona(self, persona):
        self._cola.push(persona)

    def atender(self):
        return self._cola.pop()

    def esta_vacia(self):
        return self._cola.isEmpty()

    def personas_esperando(self):
        return self._cola.size()

    # EXTENSIÓN FUNCIONAL
    def persona_abandona(self, nombre):
        cola_auxiliar = Cola()
        encontrado = False
        while not self._cola.isEmpty():
            persona = self._cola.pop()
            if persona.nombre == nombre and not encontrado:
                encontrado = True
            else:
                cola_auxiliar.push(persona)

        # Restaurar cola original
        while not cola_auxiliar.isEmpty():
            self._cola.push(cola_auxiliar.pop())
        return encontrado