
print("=== JUEGO ADIVINA EL NUMERO ===")
print("Piensa en un numero entre 1 y 100.")
print("Yo intentare adivinarlo.")

# Inicializar variables
limite_inferior = 1
limite_superior = 100
intentos = 0

# Iniciar el juego
while limite_inferior <= limite_superior:

    # Calcular el punto medio
    propuesto = (limite_inferior + limite_superior) // 2

    print("\n¿Tu numero es", propuesto, "?")

    # Solicitar respuesta
    while True:
        respuesta = input("Responde (mayor / menor / correcto): ").lower()

        if respuesta == "mayor" or respuesta == "menor" or respuesta == "correcto":
            break
        else:
            print("Respuesta no valida. Intenta nuevamente.")

    # Contar intentos
    intentos = intentos + 1

    # Evaluar respuesta
    if respuesta == "mayor":
        limite_inferior = propuesto + 1

    elif respuesta == "menor":
        limite_superior = propuesto - 1

    else:
        print("\n¡Excelente! He encontrado tu numero.")
        print("Tu numero era:", propuesto)
        print("Numero de intentos:", intentos)
        break

# Verificar si existen contradicciones
if limite_inferior > limite_superior:
    print("\nTus respuestas son contradictorias.")
    print("No existen numeros posibles.")


