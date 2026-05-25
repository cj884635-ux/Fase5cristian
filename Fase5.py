# ---------------------------------------------------------
# Nombre del estudiante: cristian duvan Jimenez Moreno
# grupo: 213022_936
# Programa: Ingeniería Industrial
# Código fuente: Autoría propia
# ---------------------------------------------------------

# Matriz: [ID Cliente, Duración (segundos), Eventos Clics]

sesiones = [
    ["C001", 250, 12],
    ["C002", 45, 2],
    ["C003", 120, 5],
    ["C004", 300, 15],
    ["C005", 70, 1]
]

# ---------------------------------------------------------
# Función para clasificar el compromiso
# ---------------------------------------------------------

def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# ---------------------------------------------------------
# Menú principal
# ---------------------------------------------------------

while True:

    print("\n╔════════════════════════════════════════════╗")
    print("║     SISTEMA DE COMPROMISO DE SESIONES     ║")
    print("╚════════════════════════════════════════════╝")

    print("1. Ver informe de sesiones")
    print("2. Agregar nueva sesión")
    print("3. Salir")

    opcion = input("Seleccione una opción: ")

    # -----------------------------------------------------
    # OPCIÓN 1
    # -----------------------------------------------------

    if opcion == "1":

        print("\n╔════════════════════════════════════════════╗")
        print("║        INFORME DE CLASIFICACIONES         ║")
        print("╚════════════════════════════════════════════╝")

        for sesion in sesiones:

            id_cliente = sesion[0]
            duracion = sesion[1]
            clics = sesion[2]

            clasificacion = clasificar_compromiso(duracion, clics)

            print("--------------------------------------------")
            print("ID Cliente:", id_cliente)
            print("Duración:", duracion, "segundos")
            print("Clics:", clics)
            print("Clasificación:", clasificacion)

    # -----------------------------------------------------
    # OPCIÓN 2
    # -----------------------------------------------------

    elif opcion == "2":

        print("\nAGREGAR NUEVA SESIÓN")

        # Validar ID
        while True:

            id_cliente = input("Ingrese el ID del cliente: ")

            if id_cliente.strip() == "":
                print("ERROR: El ID no puede estar vacío.")
                print("Intente nuevamente.\n")
            else:
                break

        # Validar duración
        while True:

            duracion = input("Ingrese la duración en segundos: ")

            if duracion.isdigit():

                duracion = int(duracion)

                if duracion > 0:
                    break
                else:
                    print("ERROR: La duración debe ser mayor que 0.")
                    print("Intente nuevamente.\n")

            else:
                print("ERROR: Debe ingresar solo números.")
                print("Intente nuevamente.\n")

        # Validar clics
        while True:

            clics = input("Ingrese la cantidad de clics: ")

            if clics.isdigit():

                clics = int(clics)

                if clics >= 0:
                    break
                else:
                    print("ERROR: Los clics no pueden ser negativos.")
                    print("Intente nuevamente.\n")

            else:
                print("ERROR: Debe ingresar solo números.")
                print("Intente nuevamente.\n")

        # Guardar datos
        sesiones.append([id_cliente, duracion, clics])

        print("\nSesión agregada correctamente.")

    # -----------------------------------------------------
    # OPCIÓN 3
    # -----------------------------------------------------

    elif opcion == "3":

        print("\nGracias por usar el sistema.")
        print("Programa finalizado.")
        break

    # -----------------------------------------------------
    # ERROR EN MENÚ
    # -----------------------------------------------------

    else:

        print("\nERROR: Opción inválida.")
        print("Por favor seleccione 1, 2 o 3.")

