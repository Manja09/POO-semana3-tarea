
class Item:
    def __init__(self, nombre, efecto):
        self.nombre = nombre
        self.efecto = efecto

    def usar(self):
        print(f"Usaste {self.nombre}: {self.efecto}")
