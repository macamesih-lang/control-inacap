from seguridad import hash_password, verificar_password, es_hash_valido
from utilidades import (
    sanitizar_rut,
    validar_correo,
    validar_rut,
    validar_texto,
)

ROLES = ("Administrador", "Doctor")


def login(usuarios):
    print("\n--- Inicio de sesión ---")

    # Sanitizamos la entrada del RUT para que coincida con el formato de la base de datos
    rut = input("RUT usuario: ").strip().replace(".", "").upper()
    password = input("Contraseña: ")

    if rut in usuarios:
        usuario = usuarios[rut]
        hash_almacenado = usuario["password"]

        if es_hash_valido(hash_almacenado):
            if verificar_password(password, hash_almacenado):
                print(f"Bienvenido {usuario['nombre']}")
                print(f"Rol: {usuario['rol']}")
                return usuario
        else:
            # Soporte de migración segura si la contraseña antigua era texto plano
            if usuario["password"] == password:
                usuario["password"] = hash_password(password)
                print(f"Bienvenido {usuario['nombre']}")
                print(f"Rol: {usuario['rol']}")
                return usuario

    print(" Credenciales incorrectas.")
    return None


def registrar_usuario(usuarios):
    print("\n--- Registrar usuario ---")

    # Validación de RUT usando la función importada
    rut = ""
    rut_valido = False
    while not rut_valido:
        rut_input = input("RUT (ej: 12345678-K): ")
        rut = rut_input.strip().replace(".", "").upper()

        if not validar_rut(rut):
            print("RUT inválido o en lista negra. Ingrese un RUT correcto.")
        elif rut in usuarios:
            print("El RUT ya está registrado. Ingrese otro.")
        else:
            rut_valido = True  # Cambiamos el estado para terminar el bucle de forma limpia

    #Validación de Nombre
    nombre = ""
    nombre_valido = False
    while not nombre_valido:
        nombre_input = input("Nombre completo: ")
        if validar_texto(nombre_input, minimo=3):
            nombre = nombre_input.strip().title()  # Formato Capitalizado Bonito
            nombre_valido = True
        else:
            print(
                "Nombre inválido. Use solo letras y asegúrese de que no esté vacío."
            )

    #Validación de Rol
    rol = ""
    rol_valido = False
    while not rol_valido:
        rol_input = input(f"Rol ({'/'.join(ROLES)}): ").strip().capitalize()
        if rol_input in ROLES:
            rol = rol_input
            rol_valido = True
        else:
            print(f"Rol inválido. Debe ser exactamente: {' o '.join(ROLES)}")

    #Validación de Contraseña (Largo mínimo por seguridad)
    password = ""
    password_valido = False
    while not password_valido:
        password_input = input("Contraseña (mínimo 8 caracteres): ")
        if len(password_input) >= 8:
            password = password_input
            password_valido = True
        else:
            print(
                "Seguridad insuficiente. La contraseña debe tener al menos 8 caracteres."
            )

   #Validación de Correo electrónico
    correo = ""
    correo_valido = False
    while not correo_valido:
        correo_input = input("Correo electrónico: ").strip().lower()
        if validar_correo(correo_input):
            correo = correo_input
            correo_valido = True
        else:
            print(
                "Formato de correo inválido (ejemplo correcto: nombre@dominio.com)."
            )

    # Guardado seguro en el diccionario de usuarios
    usuarios[rut] = {
        "rut": rut,
        "nombre": nombre,
        "rol": rol,
        "password": hash_password(password),
        "correo": correo,
    }

    print("\n✓ Usuario registrado correctamente de forma segura.")


def listar_usuarios(usuarios):
    print("\n--- Listado de usuarios ---")

    if not usuarios:
        print("No hay usuarios registrados en el sistema.")
        return

    for rut, usuario in usuarios.items():
        print(f"RUT:    {usuario['rut']}")
        print(f"Nombre: {usuario['nombre']}")
        print(f"Rol:    {usuario['rol']}")
        print(f"Correo: {usuario['correo']}")
        print("-" * 25)