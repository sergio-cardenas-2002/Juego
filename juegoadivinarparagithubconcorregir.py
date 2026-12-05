
def reconstruir_limites(historial):
    """Reconstruye los limites despues de las correcciones."""

    limite_inferior = 1
    limite_superior = 100

    for i in range(len(historial)):

        propuesta = historial[i][0]
        respuesta = historial[i][1]

        # Comprobar si la propuesta es posible
        if propuesta < limite_inferior or propuesta > limite_superior:
            return limite_inferior, limite_superior, "contradictorio", None

        if respuesta == "mayor":
            limite_inferior = propuesta + 1

        elif respuesta == "menor":
            limite_superior = propuesta - 1

        elif respuesta == "correcto":

            if i == len(historial) - 1:
                return limite_inferior, limite_superior, "correcto", propuesta
            else:
                return limite_inferior, limite_superior, "contradictorio", None

        if limite_inferior > limite_superior:
            return limite_inferior, limite_superior, "contradictorio", None

    return limite_inferior, limite_superior, "coherente", None


def corregir_historial(historial):
    """Permite modificar las respuestas anteriores."""

    print("\n--- CORRECCION DE RESPUESTAS ---")

    while True:

        # Mostrar propuestas anteriores
        for i in range(len(historial)):
            print(
                i + 1, ". Numero propuesto:", historial[i][0],
                "-> Respuesta:", historial[i][1]
            )

        seleccion = input(
            "\nIngresa el paso que deseas corregir (0 para terminar): "
        ).strip()

        if seleccion == "0":
            break

        if seleccion.isdigit() and 1 <= int(seleccion) <= len(historial):

            indice = int(seleccion) - 1
            propuesta = historial[indice][0]

            while True:

                nueva_respuesta = input(
                    "Para el numero " + str(propuesta) +
                    ", escribe mayor, menor o correcto: "
                ).strip().lower()

                if nueva_respuesta == "mayor" or nueva_respuesta == "menor" or nueva_respuesta == "correcto":

                    historial[indice] = (propuesta, nueva_respuesta)

                    # Eliminar pasos posteriores si encontro el numero
                    if nueva_respuesta == "correcto":
                        del historial[indice + 1:]

                    print("Respuesta actualizada.")
                    break

                else:
                    print("Respuesta no valida.")

        else:
            print("Numero de paso invalido.")


def jugar():

    print("=== JUEGO ADIVINA EL NUMERO (1 AL 100) ===")

    # Inicializar variables
    limite_inferior = 1
    limite_superior = 100
    intentos = 0
    historial = []

    print("\nPiensa en un numero entre 1 y 100.")
    print("Yo intentare adivinarlo.")

    # Iniciar el juego
    while True:

        # Comprobar si existen numeros posibles
        if limite_inferior <= limite_superior:

            # Calcular el punto medio
            propuesto = (limite_inferior + limite_superior) // 2

            print("\n¿Es tu numero el", propuesto, "?")

            # Validar respuesta
            while True:

                respuesta = input(
                    "Responde (mayor / menor / correcto): "
                ).strip().lower()

                if respuesta == "mayor" or respuesta == "menor" or respuesta == "correcto":
                    break

                else:
                    print("Respuesta no valida. Intenta nuevamente.")

            # Registrar respuesta
            intentos = intentos + 1
            historial.append((propuesto, respuesta))

            # Evaluar respuesta
            if respuesta == "mayor":
                limite_inferior = propuesto + 1

            elif respuesta == "menor":
                limite_superior = propuesto - 1

            elif respuesta == "correcto":
                print("\n¡Excelente! He encontrado tu numero.")
                print("Tu numero era:", propuesto)
                print("Intentos realizados:", intentos)
                break

        else:

            # Detectar contradicciones
            print("\nTus respuestas son contradictorias.")
            print("Ya no existen numeros posibles.")

            while True:

                accion = input(
                    "\n¿Deseas corregir tus respuestas o salir? "
                    "(corregir / salir): "
                ).strip().lower()

                if accion == "corregir" or accion == "salir":
                    break

                else:
                    print("Opcion no valida.")

            if accion == "salir":
                print("\nGracias por jugar.")
                break

            # Corregir respuestas
            corregir_historial(historial)

            # Reconstruir los limites
            limite_inferior, limite_superior, estado, acierto = reconstruir_limites(historial)

            if estado == "correcto":

                print("\n¡Excelente! Segun tu correccion,")
                print("tu numero era:", acierto)
                print("Intentos realizados:", intentos)
                break

            elif estado == "coherente":

                print("\nLas respuestas han sido corregidas.")
                print("Nuevo limite inferior:", limite_inferior)
                print("Nuevo limite superior:", limite_superior)
                print("La computadora continuara adivinando.")

            else:

                print("\nEl historial sigue siendo contradictorio.")
                print("Puedes volver a corregir las respuestas.")


jugar()



