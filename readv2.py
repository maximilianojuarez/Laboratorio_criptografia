from colorama import Fore, Style, init
import re
from collections import Counter

# Inicializar colorama
init(autoreset=True)

# Frecuencias de letras en español (porcentajes)
FRECUENCIAS_ES = {
    'a': 12.53, 'b': 1.42, 'c': 4.68, 'd': 5.86, 'e': 13.68, 
    'f': 0.69, 'g': 1.01, 'h': 0.70, 'i': 6.25, 'j': 0.44, 
    'k': 0.02, 'l': 4.97, 'm': 3.15, 'n': 6.71, 'o': 8.68, 
    'p': 2.51, 'q': 0.88, 'r': 6.87, 's': 7.98, 't': 4.63, 
    'u': 3.93, 'v': 0.90, 'w': 0.01, 'x': 0.22, 'y': 0.90, 'z': 0.52
}

# Palabras comunes en español
PALABRAS_COMUNES = {
    "el", "la", "los", "las", "un", "una", "unos", "unas", "y", "o", 
    "de", "del", "en", "a", "por", "para", "con", "sin", "sobre", 
    "entre", "hacia", "desde", "hasta", "durante", "mediante", 
    "qué", "quién", "cuándo", "dónde", "cómo", "por qué", 
    "hola", "mundo", "este", "es", "mensaje", "prueba", "secreto"
}

# --- Función para descifrar con desplazamiento dado ---
def descifrar_cesar(texto, desplazamiento):
    resultado = ""
    for caracter in texto:
        if caracter.isalpha():
            base = ord('A') if caracter.isupper() else ord('a')
            resultado += chr((ord(caracter) - base - desplazamiento) % 26 + base)
        else:
            resultado += caracter
    return resultado

# --- Análisis de frecuencia de letras ---
def analizar_frecuencia(texto):
    # Contar solo letras y convertir a minúsculas
    texto_limpio = re.sub(r'[^a-zA-Z]', '', texto).lower()
    total_letras = len(texto_limpio)
    
    if total_letras == 0:
        return 0
    
    # Calcular frecuencias observadas
    frecuencias_obs = Counter(texto_limpio)
    
    # Calcular similitud con frecuencias del español
    similitud = 0
    for letra, freq_teorica in FRECUENCIAS_ES.items():
        freq_observada = (frecuencias_obs.get(letra, 0) / total_letras) * 100
        similitud += min(freq_teorica, freq_observada)
    
    return similitud

# --- Detectar palabras comunes ---
def detectar_palabras_comunes(texto):
    palabras = re.findall(r'\b[a-zA-Z]+\b', texto.lower())
    if not palabras:
        return 0
    
    palabras_encontradas = [p for p in palabras if p in PALABRAS_COMUNES]
    return (len(palabras_encontradas) / len(palabras)) * 100

# --- Puntuación combinada ---
def puntuar_texto(texto):
    puntuacion_frecuencia = analizar_frecuencia(texto)
    puntuacion_palabras = detectar_palabras_comunes(texto)
    
    # Ponderar más la detección de palabras (60%) que la frecuencia (40%)
    return (puntuacion_frecuencia * 0.4) + (puntuacion_palabras * 0.6)

# --- Mostrar resultados con colores según probabilidad ---
def mostrar_resultado(shift, texto, puntuacion):
    # Asignar color según la puntuación
    if puntuacion > 70:
        color = Fore.GREEN + Style.BRIGHT
    elif puntuacion > 40:
        color = Fore.GREEN
    else:
        color = Fore.RED
    
    # Formatear el texto para mostrar
    texto_truncado = texto if len(texto) <= 80 else texto[:77] + "..."
    
    print(f"{color}Shift {shift:2} ({puntuacion:5.1f}%): {texto_truncado}")

# --- Programa principal ---
if __name__ == "__main__":
    print(Fore.CYAN + "=== DESCIFRADOR CÉSAR AVANZADO ===" + Style.RESET_ALL)
    texto_cifrado = input("Ingrese el texto cifrado recibido: ")
    
    if not texto_cifrado.strip():
        print(Fore.RED + "Error: No se ingresó texto para descifrar.")
        exit()

    resultados = []
    
    print(f"\n{Fore.CYAN}--- Analizando los 26 posibles desplazamientos ---{Style.RESET_ALL}\n")
    
    for shift in range(26):
        descifrado = descifrar_cesar(texto_cifrado, shift)
        puntuacion = puntuar_texto(descifrado)
        resultados.append((shift, descifrado, puntuacion))
        
        # Mostrar cada resultado con su puntuación
        mostrar_resultado(shift, descifrado, puntuacion)
    
    # Ordenar resultados por puntuación (mejores primero)
    resultados.sort(key=lambda x: x[2], reverse=True)
    
    # Mostrar los 3 mejores resultados
    print(f"\n{Fore.CYAN}--- MEJORES OPCIONES (ordenadas por probabilidad) ---{Style.RESET_ALL}")
    
    for i, (shift, texto, puntuacion) in enumerate(resultados[:3], 1):
        if i == 1:
            color = Fore.GREEN + Style.BRIGHT
            prefijo = "🥇 PRIMERA OPCIÓN"
        elif i == 2:
            color = Fore.YELLOW + Style.BRIGHT
            prefijo = "🥈 SEGUNDA OPCIÓN"
        else:
            color = Fore.CYAN + Style.BRIGHT
            prefijo = "🥉 TERCERA OPCIÓN"
        
        print(f"\n{color}{prefijo} - Shift {shift} ({puntuacion:.1f}% de coincidencia):")
        print(f"{color}{texto}")
    
    # Mostrar análisis detallado del mejor resultado
    mejor_shift, mejor_texto, mejor_puntuacion = resultados[0]
    
    print(f"\n{Fore.CYAN}--- ANÁLISIS DETALLADO DEL MEJOR RESULTADO ---{Style.RESET_ALL}")
    print(f"Desplazamiento: {mejor_shift}")
    print(f"Puntuación: {mejor_puntuacion:.1f}%")
    print(f"Texto descifrado: {Fore.GREEN}{mejor_texto}")
    
    # Análisis de frecuencia del texto descifrado
    if any(c.isalpha() for c in mejor_texto):
        print(f"\n{Fore.CYAN}Análisis de frecuencia:")
        texto_limpio = re.sub(r'[^a-zA-Z]', '', mejor_texto).lower()
        total_letras = len(texto_limpio)
        
        if total_letras > 0:
            frecuencias = Counter(texto_limpio)
            print("Letras más comunes encontradas:")
            
            for letra, count in frecuencias.most_common(5):
                porcentaje = (count / total_letras) * 100
                print(f"  {letra}: {count} veces ({porcentaje:.1f}%)")
    
    # Palabras comunes detectadas
    palabras = re.findall(r'\b[a-zA-Z]+\b', mejor_texto.lower())
    palabras_detectadas = [p for p in palabras if p in PALABRAS_COMUNES]
    
    if palabras_detectadas:
        print(f"\n{Fore.CYAN}Palabras comunes detectadas: {Fore.WHITE}{', '.join(palabras_detectadas)}")