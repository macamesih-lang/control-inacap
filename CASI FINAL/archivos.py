# ============================================================
# Módulo de guardado de archivos - version mejorada (OWASP SAMM).
# Cifrado de datos sensibles en reposo.
# ============================================================

from seguridad import cifrar_texto, descifrar_texto


def guardar_usuarios(nombre_archivo, usuarios):
    """Guarda usuarios con passwords hasheados y campos sensibles cifrados."""
    try:
        with open(nombre_archivo, "w", encoding="utf-8") as archivo:
            for rut in usuarios:
                u = usuarios[rut]
                correo_cifrado = cifrar_texto(u["correo"])
                linea = f"{u['rut']};{u['nombre']};{u['rol']};{u['password']};{correo_cifrado}\n"
                archivo.write(linea)
    except IOError as e:
        print(f"Error al guardar usuarios: {e}")


def cargar_usuarios(nombre_archivo):
    """Carga usuarios descifrando campos sensibles."""
    usuarios = {}
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                datos = linea.strip().split(";")
                if len(datos) >= 5:
                    rut = datos[0]
                    try:
                        correo = descifrar_texto(datos[4])
                    except Exception:
                        correo = datos[4]
                    usuarios[rut] = {
                        "rut": datos[0],
                        "nombre": datos[1],
                        "rol": datos[2],
                        "password": datos[3],
                        "correo": correo,
                    }
    except FileNotFoundError:
        print(f"Archivo {nombre_archivo} no encontrado. Se creará uno nuevo.")
    except IOError as e:
        print(f"Error al leer usuarios: {e}")
    return usuarios



def guardar_pacientes(nombre_archivo, pacientes):
    try:
        with open(nombre_archivo, "w", encoding="utf-8") as archivo:
            for rut, datos in pacientes.items():
                linea = (
                    f"{datos.get('rut', rut)};{datos.get('nombre', '')};"
                    f"{datos.get('edad', '')};{datos.get('direccion', '')};"
                    f"{datos.get('telefono', '')}\n"
                )
                archivo.write(linea)
    except IOError as e:
        print(f"Error crítico al guardar el archivo de pacientes: {e}")


def cargar_pacientes(nombre_archivo):
    """Carga pacientes descifrando datos sensibles."""
    pacientes = {}
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                datos = linea.strip().split(";")
                if len(datos) >= 5:
                    rut = datos[0]
                    try:
                        direccion = descifrar_texto(datos[3])
                    except Exception:
                        direccion = datos[3]
                    try:
                        telefono = descifrar_texto(datos[4])
                    except Exception:
                        telefono = datos[4]
                    pacientes[rut] = {
                        "rut": datos[0],
                        "nombre": datos[1],
                        "edad": datos[2],
                        "direccion": direccion,
                        "telefono": telefono,
                    }
    except FileNotFoundError:
        print(f"Archivo {nombre_archivo} no encontrado. Se creará uno nuevo.")
    except IOError as e:
        print(f"Error al leer pacientes: {e}")
    return pacientes


def guardar_diagnosticos(nombre_archivo, diagnosticos):
    """Guarda diagnósticos con el contenido médico cifrado."""
    try:
        with open(nombre_archivo, "w", encoding="utf-8") as archivo:
            for d in diagnosticos:
                diag_cifrado = cifrar_texto(d["diagnostico"])
                trat_cifrado = cifrar_texto(d["tratamiento"])
                linea = f"{d['rut_paciente']};{d['fecha']};{diag_cifrado};{trat_cifrado};{d['rut_doctor']}\n"
                archivo.write(linea)
    except IOError as e:
        print(f"Error al guardar diagnósticos: {e}")


def cargar_diagnosticos(nombre_archivo):
    """Carga diagnósticos descifrando contenido médico."""
    diagnosticos = []
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                datos = linea.strip().split(";")
                if len(datos) >= 5:
                    try:
                        diagnostico = descifrar_texto(datos[2])
                    except Exception:
                        diagnostico = datos[2]
                    try:
                        tratamiento = descifrar_texto(datos[3])
                    except Exception:
                        tratamiento = datos[3]
                    diagnosticos.append({
                        "rut_paciente": datos[0],
                        "fecha": datos[1],
                        "diagnostico": diagnostico,
                        "tratamiento": tratamiento,
                        "rut_doctor": datos[4],
                    })
    except FileNotFoundError:
        print(f"Archivo {nombre_archivo} no encontrado. Se creará uno nuevo.")
    except IOError as e:
        print(f"Error al leer diagnósticos: {e}")
    return diagnosticos
