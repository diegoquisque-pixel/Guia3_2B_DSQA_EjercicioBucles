# Diego Quisque

import pyfiglet
from colorama import init, Fore, Back, Style

init()

# Alonzo = Amarillo
titulo = pyfiglet.figlet_format("ALONZO")
print(titulo)
print(Fore.YELLOW + titulo + Style.RESET_ALL)
print(Fore.LIGHTRED_EX + "Texto en color rojo brillante")

# Ejercicios de GUIA3
#bucles en Python
numero  = int (input("introduce un numero entero positivo: "))
for i in range (numero , -1, -1):
    print(i, end= ", ")