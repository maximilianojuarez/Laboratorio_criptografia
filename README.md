# Herramientas de Criptografía

Este repositorio contiene una colección de herramientas de criptografía implementadas en Python para fines educativos y de investigación.

## Contenido

### 🔐 Cifrado César (`cesar.py`)
Implementación básica del algoritmo de cifrado César con simulación de IA generativa como asistente explicativo.

**Características:**
- Cifrado de texto con desplazamiento personalizable
- Preserva mayúsculas y minúsculas
- Mantiene caracteres no alfabéticos intactos

**Uso:**
```bash
python cesar.py
```

### 🔓 Descifrador César Avanzado (`readv2.py`)
Herramienta avanzada para descifrar texto cifrado con César usando análisis de frecuencia y detección de palabras comunes.

**Características:**
- Prueba automáticamente los 26 posibles desplazamientos
- Análisis de frecuencia de letras en español
- Detección de palabras comunes
- Sistema de puntuación para identificar el texto más probable
- Interfaz colorizada para mejor visualización

**Uso:**
```bash
python readv2.py
```

### 📡 Comunicación ICMP (`pingv4.py`)
Herramienta para enviar mensajes carácter por carácter a través de paquetes ICMP usando Scapy.

**Características:**
- Envío de texto vía ICMP
- Sequence numbers incrementales
- ID personalizable para los paquetes
- Ideal para comunicación encubierta

**Uso:**
```bash
sudo python pingv4.py  # Requiere privilegios de administrador
```

## Requisitos

### Dependencias Python
```bash
pip install scapy colorama
```

### Requisitos del sistema
- Python 3.6 o superior
- Para `pingv4.py`: privilegios de administrador (root/sudo) para crear paquetes ICMP

## Instalación

1. Clona este repositorio:
```bash
git clone https://github.com/maximilianojuarez/Laboratorio_criptografia.git
cd Laboratorio_criptografia
```

2. Instala las dependencias:
```bash
pip install -r requirements.txt
```

## Ejemplos de uso

### Cifrado César
```python
# Ejemplo: cifrar "Hola Mundo" con desplazamiento 3
# Resultado: "Krod Pxqgr"
```

### Descifrado César
```python
# Entrada: "Krod Pxqgr"
# El programa automáticamente identifica que el desplazamiento 23 
# produce "Hola Mundo" con alta probabilidad
```

### ICMP Messaging
```python
# Envía "SECRETO" a 192.168.1.1
# Cada letra se envía en un paquete ICMP separado
```

## Consideraciones de Seguridad

⚠️ **Advertencia**: Estas herramientas son solo para fines educativos. El cifrado César es extremadamente débil y no debe usarse para proteger información sensible.

⚠️ **ICMP**: El envío de paquetes ICMP personalizados puede ser detectado por sistemas de monitoreo de red. Úsalo solo en redes propias o con autorización explícita.

## Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -am 'Agrega nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Abre un Pull Request

## Licencia

Este proyecto está bajo la Licencia MIT - ver el archivo [LICENSE](LICENSE) para más detalles.

## Autor

Desarrollado por Maximiliano Juarez como proyecto educativo de criptografía.
