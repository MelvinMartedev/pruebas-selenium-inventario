"""Fixtures compartidas y captura automática de pantalla por escenario."""
import base64
import html
import os
import re

import pytest
from pytest_html import extras
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from config import CLAVE, USUARIO, nombre_unico
from pages.login_page import LoginPage
from pages.productos_page import ProductosPage

CARPETA_CAPTURAS = os.path.join("reports", "screenshots")
os.makedirs(CARPETA_CAPTURAS, exist_ok=True)


@pytest.fixture
def driver():
    opciones = Options()
    if os.getenv("HEADLESS") == "1":
        opciones.add_argument("--headless=new")
    opciones.add_argument("--window-size=1366,900")
    opciones.add_experimental_option("excludeSwitches", ["enable-logging"])
    opciones.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    d = webdriver.Chrome(options=opciones)
    yield d
    d.quit()


@pytest.fixture
def productos(driver):
    """Sesión iniciada, en /productos, con datos de prueba limpios antes y después."""
    LoginPage(driver).entrar(USUARIO, CLAVE)
    pagina = ProductosPage(driver)
    pagina.abrir()
    pagina.limpiar_datos_de_prueba()
    yield pagina
    pagina.limpiar_datos_de_prueba()


@pytest.fixture
def producto(productos):
    """Crea un producto de prueba y devuelve (nombre, categoria)."""
    nombre = nombre_unico()
    categoria = nombre_unico().replace("QA-", "QA-Cat-")
    _, clase = productos.crear(nombre, categoria, "99.99", "7")
    assert clase == "ok"
    productos.esperar_fila(nombre)
    productos.esperar_sin_mensaje()  # que el aviso "Producto creado" no contamine la prueba
    return nombre, categoria


# ---------- reporte HTML: columna de descripción + captura por escenario ----------
def pytest_html_results_table_header(cells):
    cells.insert(2, "<th>Descripción</th>")


def pytest_html_results_table_row(report, cells):
    cells.insert(2, f"<td>{html.escape(getattr(report, 'description', ''))}</td>")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    salida = yield
    reporte = salida.get_result()
    reporte.description = (item.function.__doc__ or "").strip()
    if reporte.when != "call":
        return
    d = item.funcargs.get("driver")
    if d is None:
        return
    try:
        png = d.get_screenshot_as_png()
    except Exception:
        return
    nombre = re.sub(r"[^A-Za-z0-9_.-]+", "_", item.nodeid)
    with open(os.path.join(CARPETA_CAPTURAS, f"{nombre}.png"), "wb") as f:
        f.write(png)
    reporte.extras = getattr(reporte, "extras", []) + [
        extras.png(base64.b64encode(png).decode())
    ]
