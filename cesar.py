# Programa en Python 3 para cifrar texto con el algoritmo César
# Incluye una simulación de uso de IA Generativa como asistente explicativo

def cifrado_cesar(texto, desplazamiento):
    resultado = ""
    for caracter in texto:
        if caracter.isalpha():  # Solo ciframos letras
            # Manejo mayúsculas o minúsculas
            base = ord('A') if caracter.isupper() else ord('a')
            # Aplicar desplazamiento
            resultado += chr((ord(caracter) - base + desplazamiento) % 26 + base)
        else:
            # Si no es letra, se deja igual
            resultado += caracter
    return resultado


# -------------------------------
# "IA generativa" como explicación
# -------------------------------
def ia_generativa_explicacion(texto, desplazamiento, resultado):
    return f"Texto original: '{texto}'\n" \
           f"Desplazamiento usado: {desplazamiento}\n" \
           f"Texto cifrado con César: '{resultado}'\n" \
          

# Programa principal
if __name__ == "__main__":
    # Entrada de usuario
    texto = input("Ingrese el texto a cifrar: ")
    desplazamiento = int(input("Ingrese el desplazamiento: "))

    # Cifrado
    texto_cifrado = cifrado_cesar(texto, desplazamiento)

    # Explicación de IA
    explicacion = ia_generativa_explicacion(texto, desplazamiento, texto_cifrado)

    # Mostrar resultados
    print("\n--- RESULTADO ---")
    print(explicacion)

