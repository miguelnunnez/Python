import random

def elegir_palabra(*palabras):
    return random.choice(palabras).lower()

def mostrar_tablero(palabra_secreta, letras_acertadas):
    tablero = []
    for letra in palabra_secreta:
        if letra in letras_acertadas:
            tablero.append(letra)
        else:
            tablero.append("_")
    return " ".join(tablero)

def pedir_letra(letras_usadas):
    while True:
        letra = input("Elige una letra: ").strip().lower()
        if len(letra) != 1 or not letra.isalpha():
            print("⚠️ Entrada inválida. Ingresa solo UNA letra del abecedario.")
        elif letra in letras_usadas:
            print(f"⚠️ Ya probaste la letra '{letra}'. Intenta con otra diferente.")
        else:
            return letra

def iniciar_ahorcado(*palabras, **configuracion):
    print("=================================================\n          JUEGO DEL AHORCADO MODULAR 1.0\n=================================================\n")
    vidas = configuracion.get("vidas", 6)
    pista = configuracion.get("pista", "Categoría general")
    palabra_secreta = elegir_palabra(*palabras)
    letras_acertadas = []
    letras_incorrectas = []
    print(f"💡 Pista de la partida: {pista}")
    print(f"❤️ Tienes {vidas} vidas disponibles. ¡Comencemos!\n")
    while vidas > 0:
        estado_actual = mostrar_tablero(palabra_secreta, letras_acertadas)
        print(f"Palabra:  {estado_actual}")
        print(f"Fallos:   {letras_incorrectas} | Vidas restantes: {vidas}")
        if "_" not in estado_actual:
            print(f"\n🎉 ¡VICTORIA! Descubriste la palabra secreta: '{palabra_secreta.upper()}'")
            return
        intento = pedir_letra(letras_acertadas + letras_incorrectas)
        if intento in palabra_secreta:
            letras_acertadas.append(intento)
            print(f"✅ ¡Bien hecho! La letra '{intento}' está en la palabra.\n")
        else:
            letras_incorrectas.append(intento)
            vidas -= 1
            print(f"❌ Fallaste. La letra '{intento}' no aparece.\n")
    print(f"💀 ¡AHORCADO! Te quedaste sin vidas. La palabra secreta era: '{palabra_secreta.upper()}'")


iniciar_ahorcado("python", "algoritmo", "variable", "funcion", "diccionario",
        vidas=5,
        pista="Conceptos fundamentales de programación"
    )