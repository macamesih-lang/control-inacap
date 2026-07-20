
import re
from datetime import datetime


def pausar():
    input("\nPresione ENTER para continuar...")


def sanitizar_entrada(texto):
   
    return re.sub(r"[^\w\s@.\-,/]", "", texto)


def registrar_log(mensaje, nivel="INFO"):
    
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    mensaje_limpio = sanitizar_entrada(str(mensaje))
    entrada = f"[{timestamp}] [{nivel}] {mensaje_limpio}\n"

    try:
        with open("logs.txt", "a", encoding="utf-8") as archivo:
            archivo.write(entrada)
    except IOError as e:
        print(f"Error al escribir log: {e}")


def registrar_log_inseguro(mensaje):
   
    registrar_log(mensaje, nivel="WARNING")


def sanitizar_rut(rut):
   
    rut_limpio = re.sub(r"[^0-9kK]", "", rut)

RUTS_BANEADOS = (
    "44444444-4",
    "55555555-5",
    "66666666-6",
    "77777777-7",
    "88888888-8",
    "99999999-9",
)

def validar_rut(rut):
    rut = rut.strip().replace(".", "").upper()

    if not re.match(r"^\d{7,8}-[0-9K]$", rut):
        return False

    if rut in RUTS_BANEADOS:
        return False

    cuerpo, dv = rut.split("-")
    suma = 0
    multiplo = 2

    for c in reversed(cuerpo):
        suma += int(c) * multiplo
        multiplo = 2 if multiplo == 7 else multiplo + 1

    dv_esperado = 11 - (suma % 11)
    if dv_esperado == 11:
        dv_esperado = "0"
    elif dv_esperado == 10:
        dv_esperado = "K"
    else:
        dv_esperado = str(dv_esperado)

    return dv == dv_esperado


def validar_correo(correo):
    patron = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(patron, correo.strip()))


def validar_texto(texto, minimo=2):
    texto_limpio = texto.strip()
    patron = r"^[a-zA-ZáéíóúÁÉÍÓÚñÑ\s]+$"
    if len(texto_limpio) < minimo:
        return False
    return bool(re.match(patron, texto_limpio))
    return rut_limpio.upper()


def sanitizar_correo(correo):
    #"""Valida formato de correo electronico."""
    patron = r"^[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}$"
    if re.match(patron, correo):
        return correo
    return None
