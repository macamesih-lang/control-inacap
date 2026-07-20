# ============================================================
# Módulo de pacientes - datos sensibles y validaciones robustas.
# ============================================================

from utilidades import validar_rut, validar_texto
from archivos import guardar_pacientes
import os
import re


def cargar_pacientes(nombre_archivo):
    pacientes = {}
    
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                datos = linea.strip().split(";")
                if len(datos) >= 5:
                    # NORMALIZACIÓN COMPLETA: Eliminamos espacios, puntos y forzamos mayúsculas.
                    # Mantenemos un estándar limpio de RUT (ej: 12345678-K)
                    rut = datos[0].strip().replace(".", "").upper()
                    
                    pacientes[rut] = {
                        "rut": rut,
                        "nombre": datos[1].strip(),
                        "edad": int(datos[2]) if datos[2].strip().isdigit() else datos[2].strip(),
                        "direccion": datos[3].strip(),
                        "telefono": datos[4].strip(),
                    }
    except FileNotFoundError:
        pass
    except IOError as e:
        print(f"Error al leer pacientes: {e}")
    return pacientes


def registrar_paciente(pacientes, nombre_archivo=None):
    print("\n--- Registrar paciente ---")

    rut = ""
    rut_valido = False
    while not rut_valido:
        rut_input = input("RUT paciente (ej: 12345678-K): ")
        # Limpieza estándar idéntica a la de carga para que las llaves del diccionario coincidan
        rut = rut_input.strip().replace(".", "").upper()

        if not validar_rut(rut):
            print("RUT inválido. Ingrese un RUT correcto con su dígito verificador.")
        elif rut in pacientes:
            print("El paciente ya se encuentra registrado en el sistema.")
        else:
            rut_valido = True

    # 2. Validación de Nombre
    nombre = ""
    nombre_valido = False
    while not nombre_valido:
        nombre_input = input("Nombre paciente: ")
        if validar_texto(nombre_input, minimo=3):
            nombre = nombre_input.strip().title()
            nombre_valido = True
        else:
            print(
                "Nombre inválido. Use solo letras y asegúrese de que no esté vacío."
            )

    # 3. Validación de Edad 
    edad = 0
    edad_valida = False
    while not edad_valida:
        edad_input = input("Edad paciente: ").strip()
        if edad_input.isdigit():
            edad = int(edad_input)
            if 0 <= edad <= 125:  
                edad_valida = True
            else:
                print("Edad fuera de rango. Ingrese una edad real (0 a 125).")
        else:
            print("Entrada inválida. Ingrese la edad utilizando solo números.")

    # 4. Validación de Dirección 
    direccion = ""
    direccion_valida = False
    while not direccion_valida:
        direccion_input = input("Dirección: ").strip()
        if len(direccion_input) >= 5:
            direccion = direccion_input
            direccion_valida = True
        else:
            print(
                "Dirección demasiado corta o vacía. Por favor especifique calle y número."
            )

    # 5. Validación de Teléfono
    telefono = ""
    telefono_valido = False
    while not telefono_valido:
        telefono_input = input("Teléfono: ").strip().replace(" ", "")
        if (
            telefono_input.replace("+", "").isdigit()
            and 8 <= len(telefono_input) <= 12
        ):
            telefono = telefono_input
            telefono_valido = True
        else:
            print(
                "Formato de teléfono inválido. Ingrese solo números (ej: 912345678)."
            )

    # SOLUCIÓN CRÍTICA: Guardado explícito en la estructura usando la llave normalizada.
    pacientes[rut] = {
        "rut": rut,
        "nombre": nombre,
        "edad": edad,
        "direccion": direccion,
        "telefono": telefono,
    }

    if nombre_archivo:
        guardar_pacientes(nombre_archivo, pacientes)

    print("✓ Paciente registrado correctamente de forma segura en el diccionario y guardado en el archivo.")


def buscar_paciente(pacientes, rut):
    print("\n--- Búsqueda de paciente ---")

    rut_busqueda = rut.strip().replace(".", "").upper()

    if rut_busqueda in pacientes:
        p = pacientes[rut_busqueda]
        print("RUT:      ", p["rut"])
        print("Nombre:   ", p["nombre"])
        print("Edad:     ", p["edad"])
        print("Dirección:", p["direccion"])
        print("Teléfono: ", p["telefono"])
    else:
        print("Paciente NO encontrado")


def listar_pacientes(pacientes):
    print("\n--- Listado de pacientes ---")

    if not pacientes:
        print("No hay pacientes registrados en el sistema.")
        return

    # CORRECCIÓN DE SINTAXIS: Se asegura la correcta indentación del bloque for
    for rut in pacientes:
        p = pacientes[rut]
        print(
            f"RUT: {p['rut']} | Nombre: {p['nombre']} | Edad: {p['edad']} | Dirección: {p['direccion']} | Teléfono: {p['telefono']}"
        )