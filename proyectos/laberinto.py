# Juego: 
# Integrantes: Tapia Hernandez Jesus Adrian, Maria Jose Sanchez Carrillo
# Fecha: 29/11/2026

import random


def crear_laberinto():
    """Crea y regresa la matriz que representa el laberinto."""
    laberinto = [
        [".", ".", "T", ".", "O"],
        ["#", "#", ".", "#", "."],
        ["O", ".", ".", "#", "."],
        [".", "#", "T", ".", "."],
        [".", ".", ".", ".", "E"]
    ]
    return laberinto


def mostrar_reglas():
    """Muestra las reglas y los controles del juego."""
    print("\n===== EL LABERINTO PERDIDO =====")
    print("Tu objetivo es encontrar la salida de la mazmorra.")
    print("\nControles:")
    print("W = Arriba")
    print("S = Abajo")
    print("A = Izquierda")
    print("D = Derecha")
    print("Q = Salir del juego")

    print("\nSímbolos del laberinto:")
    print("P = Jugador")
    print("# = Pared")
    print(". = Camino")
    print("O = Objeto")
    print("T = Trampa")
    print("E = Salida")

    print("\nReglas:")
    print("- Comienzas con las vidas que elijas.")
    print("- Cada objeto encontrado aumenta tu puntaje.")
    print("- Cada trampa te quita una vida.")
    print("- Si llegas a la salida, ganas.")
    print("- Si pierdes todas tus vidas, pierdes.")


def mostrar_laberinto(matriz, fila_jugador, columna_jugador):
    """Muestra la matriz y la posición actual del jugador."""
    print("\n===== MAPA =====")

    for fila in range(len(matriz)):
        for columna in range(len(matriz[fila])):

            if fila == fila_jugador and columna == columna_jugador:
                print("P", end=" ")
            else:
                print(matriz[fila][columna], end=" ")

        print()


def pedir_vidas():
    """Solicita un número de vidas y valida que esté entre 1 y 5."""
    while True:
        entrada = input("\n¿Cuántas vidas deseas tener? (1-5): ").strip()

        if entrada == "":
            print("No puedes dejar el espacio vacío.")
            continue

        if not entrada.isdigit():
            print("Error: debes introducir un número.")
            continue

        vidas = int(entrada)

        if 1 <= vidas <= 5:
            return vidas
        else:
            print("Elige un número entre 1 y 5.")


def mover_jugador(matriz, fila, columna, movimiento):
    """Calcula la nueva posición y comprueba que el movimiento sea válido."""

    nueva_fila = fila
    nueva_columna = columna

    if movimiento == "w":
        nueva_fila -= 1
    elif movimiento == "s":
        nueva_fila += 1
    elif movimiento == "a":
        nueva_columna -= 1
    elif movimiento == "d":
        nueva_columna += 1
    else:
        return fila, columna, False

    # Comprobar los límites del laberinto
    if (nueva_fila < 0 or nueva_fila >= len(matriz)
            or nueva_columna < 0
            or nueva_columna >= len(matriz[0])):
        print("No puedes salir de los límites del mapa.")
        return fila, columna, False

    # Comprobar si existe una pared
    if matriz[nueva_fila][nueva_columna] == "#":
        print("Hay una pared. No puedes pasar.")
        return fila, columna, False

    return nueva_fila, nueva_columna, True


def procesar_casilla(matriz, fila, columna, vidas, puntos, inventario):
    """Procesa los objetos o trampas que encuentra el jugador."""

    casilla = matriz[fila][columna]

    if casilla == "O":
        print("\n¡Encontraste un objeto!")
        puntos += 10
        inventario.append("Objeto misterioso")
        matriz[fila][columna] = "."

    elif casilla == "T":
        mensaje = random.choice([
            "¡Cuidado! Pisaste una trampa.",
            "¡Una trampa se activó!",
            "¡Has caído en una trampa!"
        ])

        print("\n" + mensaje)
        vidas -= 1
        matriz[fila][columna] = "."

    return vidas, puntos, inventario


def jugar(vidas):
    """Organiza una partida completa del laberinto."""

    matriz = crear_laberinto()

    # Posición inicial
    fila = 0
    columna = 0

    # Contadores y acumuladores
    puntos = 0
    turnos = 0

    # Lista para guardar los objetos encontrados
    inventario = []

    gano = False
    salir = False

    mostrar_reglas()

    # Ciclo principal del juego
    while vidas > 0 and not gano and not salir:

        mostrar_laberinto(matriz, fila, columna)

        print("\nVidas:", vidas)
        print("Puntaje:", puntos)
        print("Turnos:", turnos)

        print("Objetos encontrados:", len(inventario))

        movimiento = input("\n¿Hacia dónde quieres moverte? ").strip().lower()

        # Validar entrada vacía
        if movimiento == "":
            print("Debes introducir una opción.")
            continue

        # Salir voluntariamente
        if movimiento == "q":
            salir = True
            break

        # Validar movimiento
        if movimiento not in ["w", "a", "s", "d"]:
            print("Movimiento incorrecto. Utiliza W, A, S o D.")
            continue

        # Actualizar posición
        nueva_fila, nueva_columna, valido = mover_jugador(
            matriz, fila, columna, movimiento
        )

        if not valido:
            continue

        fila = nueva_fila
        columna = nueva_columna

        turnos += 1

        # Procesar objetos y trampas
        vidas, puntos, inventario = procesar_casilla(
            matriz, fila, columna, vidas, puntos, inventario
        )

        # Comprobar si encontró la salida
        if matriz[fila][columna] == "E":
            gano = True
            break

        print("\nMovimiento realizado.")

    # Resultado de la partida
    print("\n===== FIN DE LA PARTIDA =====")

    if gano:
        print("¡Felicidades! Encontraste la salida.")
    elif vidas <= 0:
        print("Te quedaste sin vidas. ¡Has perdido!")
    else:
        print("Has abandonado el laberinto.")

    print("Puntaje final:", puntos)
    print("Turnos realizados:", turnos)

    print("\nInventario final:")

    if len(inventario) > 0:
        for objeto in inventario:
            print("-", objeto)
    else:
        print("No encontraste objetos.")

    print("=============================")


def main():
    """Función principal que permite iniciar o repetir el juego."""

    print("¡Bienvenido a El Laberinto Perdido!")

    while True:

        vidas = pedir_vidas()

        jugar(vidas)

        respuesta = input(
            "\n¿Deseas jugar otra vez? (si/no): "
        ).strip().lower()

        if respuesta == "no":
            print("\nGracias por jugar. ¡Hasta pronto!")
            break

        elif respuesta == "si":
            print("\n¡Comenzando una nueva partida!")

        else:
            print("Respuesta no válida. El juego terminará.")
            break


# Iniciar el programa
if __name__ == "__main__":
    main()