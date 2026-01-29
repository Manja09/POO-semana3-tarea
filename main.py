from videojuego import Videojuego
from nivel import Nivel
from jugador import Jugador
from enemigo import Enemigo
from item import Item

def main():
    juego = Videojuego("Super Python", "Acción")
    nivel1 = Nivel(1, "Fácil")
    jugador1 = Jugador("Edgar", 100, 0)
    enemigo1 = Enemigo("Zombie", 50, 10)
    pocion = Item("Poción", "Recupera vida")

    juego.iniciar()
    nivel1.cargar()

    jugador1.mover()
    jugador1.atacar()
    enemigo1.atacar(jugador1)

    pocion.usar()
    juego.terminar()

if __name__ == "__main__":
    main()
