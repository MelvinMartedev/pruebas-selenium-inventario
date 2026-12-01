"""Configuración central. Se puede sobrescribir con variables de entorno."""
import os
import uuid

BASE_URL = os.getenv("BASE_URL", "http://127.0.0.1:5000").rstrip("/")
USUARIO = os.getenv("TEST_USER", "admin")
CLAVE = os.getenv("TEST_PASS", "admin")

# Todo dato creado por las pruebas empieza con este prefijo para poder limpiarlo.
PREFIJO = "QA-"


def nombre_unico():
    return f"{PREFIJO}{uuid.uuid4().hex[:8]}"
