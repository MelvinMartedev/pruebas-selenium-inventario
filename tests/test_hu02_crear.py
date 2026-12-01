import pytest

from config import nombre_unico

pytestmark = pytest.mark.hu02


def test_crear_producto_valido(productos):
    """HU-02 | Camino feliz | Un producto con datos válidos se guarda y aparece en la tabla"""
    nombre = nombre_unico()
    _, clase = productos.crear(nombre, "QA-Categoria", "12.50", "5")
    assert clase == "ok"
    cols = productos.datos(nombre)
    assert cols[2] == "QA-Categoria"
    assert cols[3] == "$12.50"
    assert cols[4] == "5"


def test_crear_con_campos_vacios(productos):
    """HU-02 | Prueba negativa | Con el formulario vacío no se envía ni se crea nada"""
    antes = productos.total_filas()
    productos.guardar()
    assert productos.campo_invalido("nombre", "valueMissing")
    assert productos.mensaje_actual() == ""
    assert productos.total_filas() == antes


def test_crear_precio_y_stock_en_cero(productos):
    """HU-02 | Prueba de límites | Precio 0 y stock 0 (mínimos permitidos) se aceptan"""
    nombre = nombre_unico()
    _, clase = productos.crear(nombre, "QA-Limite", "0", "0")
    assert clase == "ok"
    cols = productos.datos(nombre)
    assert cols[3] == "$0.00"
    assert cols[4] == "0"


def test_crear_precio_negativo(productos):
    """HU-02 | Prueba de límites | Un precio de -0.01 (bajo el mínimo) no se guarda"""
    nombre = nombre_unico()
    productos.llenar(nombre, "QA-Limite", "-0.01", "1")
    productos.guardar()
    assert productos.campo_invalido("precio", "rangeUnderflow")
    assert productos.mensaje_actual() == ""
    assert productos.filas(nombre) == []


def test_crear_nombre_muy_largo(productos):
    """HU-02 | Prueba de límites | Un nombre de 255 caracteres recibe una respuesta controlada"""
    nombre = "QA-" + "X" * 252
    _, clase = productos.crear(nombre, "QA-Limite", "1", "1")
    assert clase in ("ok", "err")
    if clase == "ok":
        productos.esperar_fila(nombre)
    else:
        assert productos.filas(nombre) == []
