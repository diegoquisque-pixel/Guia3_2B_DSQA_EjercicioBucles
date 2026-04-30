# Diego Quisque

import pyfiglet
from colorama import init, Fore, Back, Style

init()

# Alonzo = Amarillo
titulo = pyfiglet.figlet_format("ALONZO")
print(titulo)
print(Fore.YELLOW + titulo + Style.RESET_ALL)
print(Fore.LIGHTMAGENTA_EX + "Texto en color Magenta brillante")

# Ejercicios de GUIA3
# bucles en Python
edad = int(input("¿CUantos años tienes?"))
for i in range (edad):
    print("Has cumplido "+ str(i+1)+" Años")