# Importamos random para sortear un número al azar
import random

def pedir_numero() -> int:
    """Pide un número entero del 1 al 100 y lo valida antes de devolverlo."""
    while True:
        try:
            # Intentamos convertir lo que escriba el usuario a un entero
            numero: int = int(input("Escribe un número entre 1 y 100: "))

            # Comprobamos que esté en el rango permitido
            if 1 <= numero <= 100:
                return numero
            else:
                print("Ese número está fuera de rango. Debe ser entre 1 y 100.\n")

        except ValueError:
            # Si no se pudo convertir a entero, mostramos un aviso
            print("Eso no es un número entero válido. Inténtalo de nuevo.\n")


def calificar_intentos(intentos: int) -> str:
    """Genera un comentario según la cantidad de intentos usados para ganar."""
    if intentos == 1:
        return "¡WOW! ¡Le diste a la primera!"
    elif intentos <= 3:
        return "¡Muy buen desempeño!"
    elif intentos <= 7:
        return "¡Nada mal, buen trabajo!"
    else:
        # Ganó, pero le costó bastante
        return "¡Uf, justo a tiempo, pero ganaste!"


def jugar() -> None:
    """Controla el flujo completo del juego de adivinanza."""

    # Cantidad máxima de intentos disponibles
    LIMITE_INTENTOS: int = 10

    # Se elige al azar el número que el jugador debe adivinar
    numero_secreto: int = random.randint(1, 100)

    # Cuenta cuántas veces ha intentado el jugador
    intentos: int = 0

    # Indica si ya se logró adivinar el número
    ganador: bool = False


    # Se repite mientras haya intentos disponibles y no se haya ganado
    while intentos < LIMITE_INTENTOS and not ganador:

        # Sumamos un intento más en cada vuelta
        intentos += 1
        print(f"--- Intento {intentos} de {LIMITE_INTENTOS} ---")

        # Pedimos un número válido al jugador
        intento: int = pedir_numero()

        # Verificamos si coincide con el número secreto
        if intento == numero_secreto:
            # ¡Acertó!
            ganador = True
            print(f"\n¡GANASTE! El número era {numero_secreto}.")
            print(f"Te tomó {intentos} intento(s).")
            print(calificar_intentos(intentos))

        elif intento < numero_secreto:
            # El número ingresado fue menor al secreto
            print(f"Muy bajo. El secreto es mayor que {intento}.")
            restantes: int = LIMITE_INTENTOS - intentos
            if restantes > 0:
                print(f"   Quedan {restantes} intento(s).\n")

        else:
            # El número ingresado fue mayor al secreto
            print(f"Muy alto. El secreto es menor que {intento}.")
            restantes: int = LIMITE_INTENTOS - intentos
            if restantes > 0:
                print(f"   Quedan {restantes} intento(s).\n")

    # Si se acabaron los intentos sin ganar, se muestra el número
    if not ganador:
        print("\n_____________________________________________")
        print("¡Se terminaron tus intentos!")
        print(f"El número secreto era: {numero_secreto}")
        print("¡Suerte para la próxima!")
        print("_____________________________________________")

    print("\n¡Gracias por participar! Hasta luego.")


# Este bloque solo se ejecuta si el archivo se corre directamente
if __name__ == "__main__":
    jugar()