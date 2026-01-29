from personaje import Personaje

class Jugador(Personaje):
    def __init__(self, nombre, vida, puntaje):
        super().__init__(nombre, vida)
        self.puntaje = puntaje

    def atacar(self):
        print(f"{self.nombre} está atacando")
