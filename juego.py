
import random

# Variables para guardar los resultados
victorias = 0
derrotas = 0
empates = 0

# Opciones disponibles del juego
opciones = ["piedra", "papel", "tijera"]


# Funcion para determinar el ganador
def determinar_ganador(jugador, computadora):

    if jugador == computadora:
        return "empate"

    elif jugador == "piedra" and computadora == "tijera":
        return "victoria"

    elif jugador == "papel" and computadora == "piedra":
        return "victoria"

    elif jugador == "tijera" and computadora == "papel":
        return "victoria"

    else:
        return "derrota"


# Funcion principal del juego
def jugar():

    global victorias, derrotas, empates

    print("\n--- PIEDRA, PAPEL O TIJERA ---")
    print("1. Piedra")
    print("2. Papel")
    print("3. Tijera")
    print("4. Volver al menu")

    while True:

        seleccion = input("\nSelecciona una opcion: ")

        if seleccion == "4":
            break

        elif seleccion in ["1", "2", "3"]:

            jugador = opciones[int(seleccion) - 1]

            # La computadora selecciona aleatoriamente
            computadora = random.choice(opciones)

            print("\nTu eleccion:", jugador)
            print("Eleccion de la computadora:", computadora)

            resultado = determinar_ganador(jugador, computadora)

            if resultado == "victoria":
                print("¡Felicidades! Ganaste.")
                victorias += 1

            elif resultado == "derrota":
                print("La computadora gano.")
                derrotas += 1

            else:
                print("¡Es un empate!")
                empates += 1

        else:
            print("Opcion incorrecta. Intenta nuevamente.")


# Funcion para mostrar las estadisticas
def mostrar_estadisticas():

    print("\n--- ESTADISTICAS ---")
    print("Victorias:", victorias)
    print("Derrotas:", derrotas)
    print("Empates:", empates)


# Menu principal del programa
def menu_principal():

    while True:

        print("\n==============================")
        print("   PIEDRA, PAPEL O TIJERA")
        print("==============================")
        print("1. Jugar")
        print("2. Ver estadisticas")
        print("3. Salir")

        opcion = input("\nSelecciona una opcion: ")

        if opcion == "1":
            jugar()

        elif opcion == "2":
            mostrar_estadisticas()

        elif opcion == "3":
            print("\nGracias por jugar. ¡Hasta pronto!")
            break

        else:
            print("\nOpcion no valida. Intenta nuevamente.")


# Iniciar el programa
menu_principal()
