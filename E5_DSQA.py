# Diego Quisque

import pyfiglet
from colorama import init, Fore, Back, Style

init()

# Alonzo = Amarillo
titulo = pyfiglet.figlet_format("ALONZO")
print(titulo)
print(Fore.YELLOW + titulo + Style.RESET_ALL)
print(Fore.CYAN + "Texto en color cian")

# Ejercicios de GUIA3
# Bucles en Python

# Mostremos un título para identificar el propósito del programa en consola
print("\n--- PROGRAMA 5: Puestos por Departamento (anidado) ---")

# Solicitamos al usuario la cantidad total de departamentos a ingresar
# input() devuelve una cadena, así que usamos int() para convertirlo a número entero
departamentos = int(input("¿Cuántos departamentos hay?: "))

# Creamos una lista vacía donde almacenaremos los nombres de los departamentos
nombres_departamentos = []

# Iniciamos un bucle for que se repite una vez por cada departamento
for i in range(departamentos):
    # Solicitamos el nombre del departamento actual
    # Mostramos el número usando i + 1 (porque range empieza desde 0)
    nombre = input(f"Nombre del departamento #{i + 1}: ")

    # Agregamos el nombre del departamento a la lista creada anteriormente
    nombres_departamentos.append(nombre)

    # Solicitamos al usuario cuántos puestos hay dentro de este departamento
    puestos = int(input(f"¿Cuántos puestos tiene {nombre}?: "))

    # Mostramos un subtítulo antes de listar los puestos del departamento
    print(f"\nPuestos en {nombre}:")

    # Iniciamos un segundo bucle (anidado) para listar los puestos dentro del departamento
    for j in range(1, puestos + 1):
        print(f"  - Puesto {j}")

    # Separador visual entre departamentos
    print("-" * 30)

# Opcional: Mostrar resumen final
print("\n✅ Registro completado.")
print("Departamentos registrados:")
for idx, depto in enumerate(nombres_departamentos, 1):
    print(f"  {idx}. {depto}")