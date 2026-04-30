# Diego Quisque

import pyfiglet
from colorama import init, Fore, Back, Style

init()

# Alonzo = Amarillo
titulo = pyfiglet.figlet_format("ALONZO")
print(titulo)
print(Fore.YELLOW + titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX + "Texto en color Blanco-Brillante")

# Ejercicios de GUIA3
# Bucles en Python
n = int(input("Introduce un numero entero positivo:"))
for i in  range (1,n+1,2):
    print(i, end=", ")
