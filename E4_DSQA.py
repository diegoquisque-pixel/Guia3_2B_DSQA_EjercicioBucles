
# Diego Quisque

import pyfiglet
from colorama import init, Fore, Back, Style

init()

# Alonzo = Amarillo
titulo = pyfiglet.figlet_format("ALONZO")
print(titulo)
print(Fore.YELLOW + titulo + Style.RESET_ALL)
print(Fore.YELLOW + "Texto en color Amarillo")

# Ejercicios de GUIA3
# Bucles en Python

# Se mostrara un título descriptivo para que el usuario sepa de qué trata el programa
print("\n--- PROGRAMA 4: Carga de Servidores (anidado) ---")

# Solicitamos al usuario la cantidad de servidores que desea simular
# input() captura la entrada del usuario como texto, int() lo convierte a número entero
servidores = int(input("¿Cuántos servidores desea simular?: "))

# Solicitamos al usuario la cantidad de procesos por cada servidor
procesos = int(input("¿Cuántos procesos por servidor?: "))

# Iniciamos un bucle for para recorrer cada servidor, desde 1 hasta la cantidad indicada
for i in range(1, servidores + 1):
    # Mostramos el número del servidor actual
    print(f"\nServidor #{i}:")

    # Iniciamos un segundo bucle (anidado) para los procesos de cada servidor
    # Este bucle se ejecuta completo por cada iteración del bucle exterior (cada servidor)
    for j in range(1, procesos + 1):
    # Mostramos un mensaje que indica que el proceso se está cargando
    # Usamos sangría en el print para mostrar jerarquía visual
     print(f"  - Cargando proceso {j}...")