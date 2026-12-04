# Triangulo invertido
def figura1():

    print("*" * 9)

    for i in range(1, 5):

        if i == 4:
            print(" " * 4 + "*")
        else:
            print(" " * i + "*" +
                  " " * (7 - 2 * i) + "*")


# Triangulo normal
def figura2():

    n = 5

    for i in range(n):

        if i == n - 1:
            print("*" * (2 * n - 1))

        elif i == 0:
            print(" " * (n - 1) + "*")

        else:
            print(" " * (n - 1 - i) +
                  "*" +
                  " " * (2 * i - 1) +
                  "*")


# Reloj de arena
def figura3():

    anchos = [9, 7, 5, 3, 1, 3, 5, 7, 9]

    for ancho in anchos:

        espacios = (9 - ancho) // 2

        print(" " * espacios + "*" * ancho)


# Rombo relleno
def figura4():

    anchos = [1, 3, 5, 7, 9, 7, 5, 3, 1]

    for ancho in anchos:

        espacios = (9 - ancho) // 2

        print(" " * espacios + "*" * ancho)


# Reloj de arena
def figura5():

    ancho = 9

    for i in range(ancho):

        if i == 0 or i == ancho - 1:
            print("*" * ancho)

        else:
            posicion = min(i, ancho - 1 - i)

            if posicion == 4:
                print(" " * posicion + "*")

            else:
                print(" " * posicion +
                      "*" +
                      " " * (ancho - 2 * posicion - 2) +
                      "*")


# Casa
def figura6():

    ancho = 27
    centro = ancho // 2
    alto = 22

    casa = [[" " for j in range(ancho)]
            for i in range(alto)]

    # Techo
    for i in range(14):

        if i == 13:
            for j in range(ancho):
                casa[i][j] = "*"
        else:
            casa[i][centro - i] = "*"
            casa[i][centro + i] = "*"

    # Paredes
    for i in range(14, 21):
        casa[i][0] = "*"
        casa[i][ancho - 1] = "*"

    # Ventanas
    for inicio in [3, 17]:

        for i in range(15, 20):
            for j in range(inicio, inicio + 7):

                if (i == 15 or i == 19 or
                    j == inicio or j == inicio + 6 or
                    j == inicio + 3 or i == 17):

                    casa[i][j] = "*"

    # Puerta
    for j in range(11, 16):
        casa[15][j] = "*"

    for i in range(16, 22):
        casa[i][11] = "*"
        casa[i][15] = "*"

    # Suelo
    for j in range(ancho):
        casa[21][j] = "*"

    # Mostrar la casa
    for fila in casa:
        print("".join(fila).rstrip())


# PROGRAMA PRINCIPAL
figuras = [
    figura1,
    figura2,
    figura3,
    figura4,
    figura5,
    figura6
]


input("\nPresiona ENTER para comenzar...")

# Mostrar cada figura
for i, figura in enumerate(figuras, start=1):

    print("FIGURA", i)
    print("-----------------------\n")

    figura()

    if i < len(figuras):
        input("\nPresiona ENTER para ver la siguiente figura...")
