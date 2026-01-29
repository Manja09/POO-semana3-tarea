from personaje import Personaje

class Enemigo(Personaje):
    def __init__(self, tipo, vida, dano):
        super().__init__(tipo, vida)
        self.dano = dano

    def atacar(self, jugador):
        print(f"{self.nombre} ataca causando {self.dano} de daño")
        jugador.recibir_dano(self.dano)
