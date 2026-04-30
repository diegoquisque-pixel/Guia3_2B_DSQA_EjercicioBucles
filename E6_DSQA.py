# Diego Quisque

import pyfiglet
from colorama import init, Fore, Back, Style

init()

# Alonzo = Amarillo
titulo = pyfiglet.figlet_format("ALONZO")
print(titulo)
print(Fore.YELLOW + titulo + Style.RESET_ALL)
print(Fore.MAGENTA + "Texto en color magenta")

# Ejercicios de GUIA3
# Bucles en Python
word = input("Introduce una palabra:")
for i in range (10):
 print(word)