# ============================================================
# Módulo de diagnósticos - información médica sensible.
# ============================================================

from archivos import guardar_diagnosticos
from utilidades import validar_rut


def cargar_diagnosticos(nombre_archivo):
    diagnosticos = []
    
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                datos = linea.strip().split(";")
                if len(datos) >= 5:
                    diagnostico = {
                        "rut_paciente": datos[0],
                        "fecha": datos[1],
                        "diagnostico": datos[2],
                        "tratamiento": datos[3],
                        "rut_doctor": datos[4],
                    }
                    diagnosticos.append(diagnostico)
    except FileNotFoundError:
        pass
    except IOError as e:
        print(f"Error al leer diagnósticos: {e}")
    return diagnosticos


def registrar_diagnostico(diagnosticos, pacientes, doctor_actual, nombre_archivo=None):
    print("\n--- Registrar diagnóstico ---")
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


    fecha = input("Fecha atención (dd/mm/aaaa): ")
    texto_diagnostico = input("Diagnóstico: ")
    tratamiento = input("Tratamiento indicado: ")

    nuevo = {
        "rut_paciente": rut,
        "fecha": fecha,
        "diagnostico": texto_diagnostico,
        "tratamiento": tratamiento,
        "rut_doctor": doctor_actual["rut"]
    }

    diagnosticos.append(nuevo)

    if nombre_archivo:
        guardar_diagnosticos(nombre_archivo, diagnosticos)

    print("Diagnóstico registrado correctamente y guardado en el archivo.")


def listar_diagnosticos(diagnosticos, pacientes):
    print("\n--- Listado de diagnósticos ---")

    for d in diagnosticos:
        nombre_paciente = "Paciente no registrado"
        if d["rut_paciente"] in pacientes:
            nombre_paciente = pacientes[d["rut_paciente"]]["nombre"]

        print("Paciente:", d["rut_paciente"], "-", nombre_paciente)
        print("Fecha:", d["fecha"])
        print("Diagnóstico:", d["diagnostico"])
        print("Tratamiento:", d["tratamiento"])
        print("Doctor:", d["rut_doctor"])
        print("----------------------------")


def buscar_diagnosticos_paciente(diagnosticos, pacientes, rut_paciente):
    print("\n--- Diagnósticos por paciente ---")

    encontrados = 0
    for d in diagnosticos:
        if d["rut_paciente"] == rut_paciente:
            print("Fecha:", d["fecha"])
            print("Diagnóstico:", d["diagnostico"])
            print("Tratamiento:", d["tratamiento"])
            print("Doctor:", d["rut_doctor"])
            print("----------------------------")
            encontrados = encontrados + 1

    if encontrados == 0:
        print("No existen diagnósticos registrados para este paciente.")
