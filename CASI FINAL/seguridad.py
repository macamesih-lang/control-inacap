# ============================================================
# Módulo de seguridad - cifrado y utilidades criptográficas.
# OWASP SAMM - Cifrado de datos sensibles en reposo y tránsito.
# ============================================================

import os
import hashlib
import hmac
import base64

try:
    from Crypto.Cipher import AES
    from Crypto.Random import get_random_bytes
except ImportError:  # pragma: no cover - fallback para entornos sin pycryptodome
    AES = None
    def get_random_bytes(size):
        return os.urandom(size)

ARCHIVO_CLAVE = "secret.key"


def generar_clave():
    """Genera una clave AES-256 y la guarda en disco."""
    clave = get_random_bytes(32)
    with open(ARCHIVO_CLAVE, "wb") as f:
        f.write(clave)
    os.chmod(ARCHIVO_CLAVE, 0o600)
    return clave


def cargar_clave():
    """Carga la clave desde disco. La genera si no existe."""
    if not os.path.exists(ARCHIVO_CLAVE):
        return generar_clave()
    with open(ARCHIVO_CLAVE, "rb") as f:
        return f.read()


def cifrar_texto(texto):
    """Cifra un string usando AES-256-GCM cuando está disponible."""
    if not texto:
        return ""
    if AES is None:
        return texto
    clave = cargar_clave()
    cipher = AES.new(clave, AES.MODE_GCM)
    ciphertext, tag = cipher.encrypt_and_digest(texto.encode("utf-8"))
    nonce = cipher.nonce
    return base64.b64encode(nonce + tag + ciphertext).decode("utf-8")


def descifrar_texto(texto_cifrado):
    """Descifra un string previamente cifrado con AES-256-GCM."""
    if not texto_cifrado:
        return ""
    if AES is None:
        return texto_cifrado
    clave = cargar_clave()
    datos = base64.b64decode(texto_cifrado)
    nonce = datos[:16]
    tag = datos[16:32]
    ciphertext = datos[32:]
    cipher = AES.new(clave, AES.MODE_GCM, nonce=nonce)
    plaintext = cipher.decrypt_and_verify(ciphertext, tag)
    return plaintext.decode("utf-8")


def hash_password(password):
    """Genera un hash SHA-256 de una contraseña con salt aleatorio."""
    salt = os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100000)
    return base64.b64encode(salt + digest).decode("utf-8")


def verificar_password(password, hash_almacenado):
    """Verifica una contraseña contra su hash almacenado."""
    try:
        datos = base64.b64decode(hash_almacenado)
        salt = datos[:16]
        digest_original = datos[16:]
        digest_nuevo = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100000)
        return hmac.compare_digest(digest_original, digest_nuevo)
    except Exception:
        return False


def es_hash_valido(valor):
    """Detecta si un valor ya está hasheado (para migrar datos existentes)."""
    try:
        datos = base64.b64decode(valor)
        return len(datos) == 48  # 16 salt + 32 digest
    except Exception:
        return False
