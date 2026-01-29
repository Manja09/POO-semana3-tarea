class Nivel:
    def __init__(self, numero, dificultad):
        self.numero = numero
        self.dificultad = dificultad

    def cargar(self):
        print(f"Nivel {self.numero} cargado - Dificultad {self.dificultad}")
