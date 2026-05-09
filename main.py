import random
import os
ascii_art = {"piedra": """
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""",
    "papel": """
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
""",
    "tijera": """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""}
opciones = ["piedra", "papel", "tijera"]
def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')
def pedir_jugada(nombre):
    while True:
        jugada = input(f"Elige piedra, papel o tijera: ")
        if jugada in opciones:
            return jugada
        else:
            print("Inténtalo de nuevo.")
def determinar_ganador(a, b):
    if a == b:
        return 0
    elif (a == "piedra" and b == "tijera") or \
         (a == "papel" and b == "piedra") or \
         (a == "tijera" and b == "papel"):
        return 1
    else:
        return 2
def jugar():
    print("¿Piedra, papel o tijera?")
    print("1- Dos jugadores")
    print("2- Random")

    while True:
        modo = input("Elige modo (1 o 2): ")
        if modo in ["1", "2"]:
            break
        else:
            print("Escribe 1 o 2.")

    marcador = {"Jugador 1": 0, "Jugador 2": 0}

    while True:
        limpiar_pantalla()

        if modo == "1":
            a = pedir_jugada("Jugador 1")
            limpiar_pantalla()
            b = pedir_jugada("Jugador 2")
        else:
            a = pedir_jugada("Jugador")
            b = random.choice(opciones)
            print("\nRandom ha elegido...")

        print("Jugador 1 eligió:", a)
        print(ascii_art[a])

        if modo == "1":
            print("Jugador 2 eligió:", b)
        else:
            print("Máquina eligió:", b)

        print(ascii_art[b])

        resultado = determinar_ganador(a, b)

        if resultado == 0:
            print("Empate")
        elif resultado == 1:
            print("Jugador 1 ha ganado")
            marcador["Jugador 1"] += 1
        else:
            print("Jugador 2 ha ganado" if modo == "1" else "Ha ganado el random")
            marcador["Jugador 2"] += 1

        print("\n Marcador:")
        print("Jugador 1:", marcador["Jugador 1"])
        print("Jugador 2:", marcador["Jugador 2"])

        repetir = input("\n¿Quieres jugar otra ronda?:")
        if repetir != "s":
            print("Gracias por jugar!")
            break

if __name__ == "__main__":
    jugar()

