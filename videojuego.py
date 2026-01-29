class Videojuego:
    def __init__(self, nombre, genero):
        self.nombre = nombre
        self.genero = genero
        self.estado = "Nuevo"

    def iniciar(self):
        self.estado = "En progreso"
        print(f"Juego {self.nombre} iniciado")

    def terminar(self):
        self.estado = "Terminado"
        print("Juego terminado")

