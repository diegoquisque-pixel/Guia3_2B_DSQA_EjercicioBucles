# Diego Quisque

import pyfiglet
from colorama import init, Fore, Back, Style

init()

# Alonzo = Amarillo
titulo = pyfiglet.figlet_format("ALONZO")
print(titulo)
print(Fore.YELLOW + titulo + Style.RESET_ALL)
print(Fore.GREEN + "Texto en color verde")

# Ejercicios de GUIA3
#Bucles en Python

# Mostremos un título descriptivo para que el usuario sepa qué hace el programa
print("\n--- PROGRAMA 3: Simulación de Logs de Error ---")

# Solicitamos al usuario cuántos errores desea simular
# Utilizamos input() para capturar el dato y lo convertimos a entero con int()
errores = int(input("¿Cuántos errores desea simular?: "))

# Iniciamos un bucle for que se repetirá desde 1 hasta el número ingresado por el usuario
# range(1, errores + 1) genera una secuencia del 1 al número indicado (inclusive)
for i in range(1, errores + 1):
    # En cada iteración se imprime un mensaje de error simulado con el número de error
    # Utilizamos f-string para insertar dinámicamente el valor de 'i' en el texto
    print(f"[ERROR {i}] Fallo detectado en el sistema de base de datos.")