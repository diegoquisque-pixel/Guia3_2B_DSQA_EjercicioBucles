
# Diego Quisque

import pyfiglet
from colorama import init, Fore, Back, Style

init()

# Alonzo = Amarillo
titulo = pyfiglet.figlet_format("ALONZO")
print(titulo)
print(Fore.YELLOW + titulo + Style.RESET_ALL)
print(Fore.RED + "Texto en color rojo")

# Ejercicios de GUIA3
# Inicia el bucle while

print("-- PROGRAMA 1: Registro de Asistencia --")
# Pedimos la cantidad de empleados
total_empleados = int(input("Ingrese el número de empleados a registrar: "))
# Inicializamos el contador
contador = 0
# Lista para almacenar los nombres
asistentes = []

# Inicia el bucle while
while contador < total_empleados:
    # Solicitamos el nombre
    nombre = input(f"Ingrese el nombre del empleado #{contador + 1}: ")

    # Agregamos a la lista
    asistentes.append(nombre)

    # Confirmación de registro
    print(f"{nombre} ha sido registrado.")

    # Incrementamos el contador
    contador += 1
# Mostramos los empleados registrados
print("\nListado completo:")
for persona in asistentes:
    print("- " + persona)