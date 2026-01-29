class Personaje:
    def __init__(self, nombre, vida):
        self.nombre = nombre
        self.vida = vida

    def mover(self):
        print(f"{self.nombre} se está moviendo")

    def recibir_dano(self, dano):
        self.vida -= dano
        print(f"{self.nombre} recibió {dano} de daño. Vida: {self.vida}")
