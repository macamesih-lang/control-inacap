# ============================================================
# SISTEMA MEDICONTROL - EVALUACION U4 DESARROLLO SEGURO
# Archivo principal para que estudiantes analicen y mejoren.
# Contiene vulnerabilidades intencionales con fines educativos.
# ============================================================

from usuarios import login, registrar_usuario, listar_usuarios
from pacientes import registrar_paciente, buscar_paciente, listar_pacientes
from diagnosticos import registrar_diagnostico, listar_diagnosticos, buscar_diagnosticos_paciente
from archivos import (
    guardar_usuarios, guardar_pacientes, guardar_diagnosticos,
    cargar_usuarios, cargar_pacientes, cargar_diagnosticos,
)
import utilidades
import os
import re

ARCHIVO_USUARIOS = os.getenv("DB_USUARIOS", "usuarios.txt")
ARCHIVO_PACIENTES = os.getenv("DB_PACIENTES", "pacientes.txt")
ARCHIVO_DIAGNOSTICOS = os.getenv("DB_DIAGNOSTICOS", "diagnosticos.txt")
import logging

def menu_administrador(usuario_actual, usuarios, pacientes, diagnosticos):
    opcion = ""
    try:
        while opcion != "5":
            print("\n==============================")
            print(" MENÚ ADMINISTRADOR")
            print("==============================")
            print("1. Registrar usuario")
            print("2. Listar usuarios")
            print("3. Ver todos los diagnósticos")
            print("4. Guardar información")
            print("5. Cerrar sesión")
            opcion = input("Seleccione opción: ")

            if opcion == "1":
                registrar_usuario(usuarios)
            elif opcion == "2":
                listar_usuarios(usuarios)
            elif opcion == "3":
                print("NO POSEE PERMISOS PARA VER DIAGNOSTICOS, SOLO DOCTORES PUEDEN VER DIAGNOSTICOS")
            elif opcion == "4":
                guardar_usuarios(ARCHIVO_USUARIOS, usuarios)
                guardar_pacientes(ARCHIVO_PACIENTES, pacientes)
                guardar_diagnosticos(ARCHIVO_DIAGNOSTICOS, diagnosticos)
                print("Información guardada correctamente.")
            elif opcion == "5":
                utilidades.registrar_log("Cierre de sesión administrador: " + usuario_actual["rut"])
                print("Cerrando sesión...")
            else:
                print("Opción inválida")
    except ValueError:
        print("Error: Entrada no válida.")
        logging.warning("Error de valor en el menú del Administrador.")
    except Exception:
        print("Ha ocurrido un error inesperado en el sistema.")
        logging.error("Error inesperado en menú administrador.")
    utilidades.pausar()


def menu_doctor(usuario_actual, usuarios, pacientes, diagnosticos):
    opcion = ""

    while opcion != "7":
        print("\n==============================")
        print(" MENÚ DOCTOR")
        print("==============================")
        print("1. Registrar paciente")
        print("2. Buscar paciente")
        print("3. Registrar diagnóstico")
        print("4. Ver todos los diagnósticos")
        print("5. Ver diagnósticos de un paciente")
        print("6. Guardar cambios y Salir")
        print("7. Cerrar sesión")

        opcion = input("Seleccione opción: ")
        if opcion == "1":
            registrar_paciente(pacientes, ARCHIVO_PACIENTES)
        elif opcion == "2":
            rut = input("Ingrese RUT del paciente: ")
            buscar_paciente(pacientes, rut)
        elif opcion == "3":
            registrar_diagnostico(diagnosticos, pacientes, usuario_actual, ARCHIVO_DIAGNOSTICOS)
        elif opcion == "4":
            listar_diagnosticos(diagnosticos, pacientes)
        elif opcion == "5":
            rut = input("Ingrese RUT del paciente: ")
            buscar_diagnosticos_paciente(diagnosticos, pacientes, rut)
        elif opcion == "6":
            guardar_pacientes(ARCHIVO_PACIENTES, pacientes)
            guardar_diagnosticos(ARCHIVO_DIAGNOSTICOS, diagnosticos)
            print("Pacientes y diagnósticos guardados correctamente.")
        elif opcion == "7":
            utilidades.registrar_log("Cierre de sesión doctor: " + usuario_actual["rut"])
            print("Cerrando sesión...")
        else:
            print("Opción inválida")

        utilidades.pausar()


def main():
    print("====================================")
    print(" SISTEMA CLÍNICO MEDICONTROL")
    print(" Evaluación de Desarrollo Seguro")
    print("====================================")

    usuarios = cargar_usuarios(ARCHIVO_USUARIOS)
    pacientes = cargar_pacientes(ARCHIVO_PACIENTES)
    diagnosticos = cargar_diagnosticos(ARCHIVO_DIAGNOSTICOS)

    opcion = ""

    while opcion != "2":
        print("\n1. Iniciar sesión")
        print("2. Salir")
        opcion = input("Seleccione opción: ")

        if opcion == "1":
            usuario_actual = login(usuarios)

            if usuario_actual is not None:
                utilidades.registrar_log("Ingreso exitoso: " + usuario_actual["rut"] + " - " + usuario_actual["rol"])
                if usuario_actual["rol"] == "Administrador":
                    menu_administrador(usuario_actual, usuarios, pacientes, diagnosticos)
                elif usuario_actual["rol"] == "Doctor":
                    menu_doctor(usuario_actual, usuarios, pacientes, diagnosticos)
                else:
                    print("Rol no reconocido. Contacte al administrador.")
            else:
                utilidades.registrar_log("Intento fallido de acceso", nivel="WARNING")
                print("Credenciales incorrectas")

        elif opcion == "2":
            print("Finalizando sistema...")
        else:
            print("Opción inválida")


if __name__ == "__main__":
    main()
