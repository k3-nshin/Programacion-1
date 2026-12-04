# Este programa es un juego de Memorama en la consola.
import numpy as np

cantidad_pares= 8
cantidad= cantidad_pares*2

# tarjetas
tarjetas= np.repeat(np.arange(1, cantidad_pares + 1), 2)
np.random.shuffle(tarjetas)

descubiertas= np.zeros(cantidad, dtype=bool)


# Mostrar el tablero
def mostrar_tablero(reveladas=None):

    if reveladas is None:
        reveladas = []

    print("\n★--- MEMORAMA ---★")

    for i in range(cantidad):

        if descubiertas[i] or i in reveladas:
            print(f"{i + 1:2}:{tarjetas[i]:2}", end="   ")
        else:
            print(f"{i + 1:2}: ?", end="   ")

        if (i + 1) % 4 == 0:
            print()


# Posición de jugador
def elegir_posicion(mensaje, seleccionadas):

    while True:
        try:
            posicion = int(input(mensaje)) - 1

            if posicion < 0 or posicion >= cantidad:
                print("ERROR: Posición fuera del tablero.")
            elif descubiertas[posicion]:
                print("ERROR: Esa tarjeta ya fue descubierta.")
            elif posicion in seleccionadas:
                print("ERROR: Posición no valida.")
            else:
                return posicion

        except ValueError:
            print("ERROR: Número no válido.")


# Juego principal
while not np.all(descubiertas):

    mostrar_tablero()

    # Elegir la primera tarjeta
    primera= elegir_posicion("Primera posición: ", [])

    mostrar_tablero([primera])

    # Elegir la segunda tarjeta
    segunda = elegir_posicion("Segunda posición: ", [primera])

    mostrar_tablero([primera, segunda])

    # Comprobar si son iguales
    if tarjetas[primera] == tarjetas[segunda]:

        print("\n★★¡Encontraste una pareja!★★")

        descubiertas[primera] = True
        descubiertas[segunda] = True

    else:
        print("\nLas tarjetas no coinciden.")
        input("Presiona Enter para continuar...")

# Final del juego
print("\n¡FELICIDADES! ★★★¡Encontraste todas las parejas!★★★")
mostrar_tablero()
