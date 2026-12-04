# Este programa es un juego de Blackjack en la consola.
import random

print("❤♦♣♠❤♦♣♠❤♦♣♠❤♦♣♠❤♦♣♠❤♦♣♠❤♦♣♠❤♦♣♠❤♦♣♠❤♦♣♠❤♦♣♠❤♦♣♠❤♦♣♠❤")
print("       ★★¡BIENVENIDO AL BLACKJACK!★★")
print("❤♦♣♠❤♦♣♠❤♦♣♠❤♦♣♠❤♦♣♠❤♦♣♠❤♦♣♠❤♦♣♠❤♦♣♠❤♦♣♠❤♦♣♠❤♦♣♠❤♦♣♠❤")
print("★¡Llega a 21 puntos sin pasarte!★")
print("♚Comienzas con 1000 de saldo.")
print()

saldo= 1000

# Crear la baraja
palos= ["♠", "♥", "♦", "♣"]
valores= ["A", "2", "3", "4", "5", "6", "7",
           "8", "9", "10", "J", "Q", "K"]

# Dibujar una carta
def dibujar_carta(carta):
    valor = carta[0]
    palo = carta[1]

    print("+---------+")
    print("| " + valor.ljust(8) + "|")
    print("|         |")
    print("|    " + palo + "    |")
    print("|         |")
    print("|" + valor.rjust(8) + " |")
    print("+---------+")

# Calcular los puntos de una mano
def calcular_puntos(mano):
    puntos= 0
    ases= 0

    for carta in mano:
        valor= carta[0]

        if valor == "A":
            puntos += 11
            ases += 1
        elif valor == "J" or valor == "Q" or valor == "K":
            puntos += 10
        else:
            puntos += int(valor)

    while puntos > 21 and ases > 0:
        puntos -= 10
        ases -= 1

    return puntos


# Comprobar si una mano tiene Blackjack natural
def es_blackjack(mano):
    return len(mano) == 2 and calcular_puntos(mano) == 21

# Mostrar una mano
def mostrar_mano(mano):
    for carta in mano:
        dibujar_carta(carta)

# Jugar mientras quede saldo
while saldo > 0:

    print("\n🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺")
    print("♚Saldo actual:", saldo)
    print("🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺")

    # Solicitar la apuesta
    while True:
        try:
            apuesta = int(input("¿Cuánto deseas apostar?: "))

            if apuesta <= 0:
                print("ERROR: la apuesta debe ser mayor que 0.")
            elif apuesta > saldo:
                print("ERROR: no puedes apostar más de tu saldo.")
            else:
                break

        except ValueError:
            print("ERROR: debes ingresar un número entero válido.")

    # Crear y mezclar una nueva baraja
    baraja= []

    for palo in palos:
        for valor in valores:
            baraja.append([valor, palo])

    random.shuffle(baraja)

    # Repartir las cartas iniciales
    jugador = [baraja.pop(), baraja.pop()]
    dealer = [baraja.pop(), baraja.pop()]

    print("\n♘TUS CARTAS:")
    mostrar_mano(jugador)
    print("Tus puntos:", calcular_puntos(jugador))

    print("\n♘CARTAS DEL DEALER:")
    dibujar_carta(dealer[0])

    print("+---------+")
    print("| ??????? |")
    print("|         |")
    print("|    ?    |")
    print("|         |")
    print("| ??????? |")
    print("+---------+")

    puntos_jugador = calcular_puntos(jugador)
    puntos_dealer = calcular_puntos(dealer)

    blackjack_jugador = es_blackjack(jugador)
    blackjack_dealer = es_blackjack(dealer)

    # Comprobar los Blackjacks iniciales
    if blackjack_jugador or blackjack_dealer:
        print("\nEl dealer revela sus cartas:")
        mostrar_mano(dealer)
        print("Puntos del dealer:", puntos_dealer)

        if blackjack_jugador and blackjack_dealer:
            print("¡Ambos tienen Blackjack! Es un empate.")
            print("Recuperas tu apuesta.")

        elif blackjack_jugador:
            print("¡BLACKJACK! ¡Ganaste el triple de tu apuesta!")
            saldo += apuesta * 2

        else:
            print("El dealer tiene Blackjack. Has perdido.")
            saldo -= apuesta

    else:
        # Turno del jugador
        while True:
            opcion = input(
                "\n¿Quieres pedir una carta o plantarte? "
                "[pedir/plantarse]: "
            ).lower()

            if opcion == "pedir":
                carta = baraja.pop()
                jugador.append(carta)

                print("\nTu nueva carta:")
                dibujar_carta(carta)

                print("\nTus cartas:")
                mostrar_mano(jugador)

                puntos_jugador = calcular_puntos(jugador)
                print("Tus puntos:", puntos_jugador)

                if puntos_jugador > 21:
                    print("¡Te pasaste de 21! Has perdido.")
                    break

            elif opcion == "plantarse":
                print("Te plantas con", puntos_jugador, "puntos.")
                break

            else:
                print("ERROR: Debe escribir 'pedir' o 'plantarse'.")

        # Turno del dealer si el jugador no se pasó
        if puntos_jugador <= 21:
            print("\nEl dealer revela sus cartas:")
            mostrar_mano(dealer)
            print("Puntos del dealer:", calcular_puntos(dealer))

            while calcular_puntos(dealer) < 17:
                carta = baraja.pop()
                dealer.append(carta)

                print("\n⏱El dealer pide una carta...")
                dibujar_carta(carta)

                print("\nCartas del dealer:")
                mostrar_mano(dealer)
                print("Puntos del dealer:", calcular_puntos(dealer))

            puntos_jugador = calcular_puntos(jugador)
            puntos_dealer = calcular_puntos(dealer)

            # Determinar el resultado
            if puntos_dealer > 21:
                print("\n¡El dealer se pasó! ¡Ganaste!")
                saldo += apuesta

            elif puntos_jugador > puntos_dealer:
                print("\n¡Ganaste la ronda!")
                saldo += apuesta

            elif puntos_jugador < puntos_dealer:
                print("\nEl dealer gana. Has perdido la apuesta.")
                saldo -= apuesta

            else:
                print("\n¡Empate! Recuperas tu apuesta.")

        else:
            saldo -= apuesta

    # Mostrar el saldo después de la ronda
    print("\n🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺")
    print("🂱⁷⁷⁷🃑♠ RESULTADOS DE LA RONDA ♠🂱⁷⁷⁷🃑")
    print("Saldo actual:", saldo)
    print("🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺🃜🃚🃖🃁🂭🂺")

    # Comprobar si el jugador se quedó sin saldo
    if saldo <= 0:
        print("⛀⛁Te has quedado sin saldo.⛁⛀")
        print("★★¡GRACIAS POR JUGAR!★★")
        break

    # Preguntar si quiere continuar
    while True:
        continuar = input(
            "\n¿Quieres jugar otra ronda? [si/no]: "
        ).lower()

        if continuar == "si" or continuar == "sí":
            break
        elif continuar == "no":
            print("Has terminado de jugar.")
            print("Saldo final:", saldo)
            print("★★¡GRACIAS POR JUGAR!★★")
            break
        else:
            print("ERROR: Debe escribir 'si' o 'no'.")

    if continuar == "no":
        break