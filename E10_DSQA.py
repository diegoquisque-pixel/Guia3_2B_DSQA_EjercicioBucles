# Diego Quisque

import pyfiglet
from colorama import init, Fore, Back, Style

init()

# Alonzo = Amarillo
titulo = pyfiglet.figlet_format("ALONZO")
print(titulo)
print(Fore.YELLOW + titulo + Style.RESET_ALL)
print(Fore.LIGHTGREEN_EX + "Texto en color Verde brillante")

# Bucles en Python
# Ejercicios de GUIA3
amount = float(input("¿cantidad a invertir?"))
interest = float(input("¿Interes Porcentual anual?"))
years = int (input("¿Años?"))
for i in range (years):
    amount *= 1 + interest / 100
    print("Capital tras "+str(i+1)+" años: "+str(round(amount,2)))