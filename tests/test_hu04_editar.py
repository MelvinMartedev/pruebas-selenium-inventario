import pytest

pytestmark = pytest.mark.hu04


def test_editar_producto_valido(productos, producto):
    """HU-04 | Camino feliz | Al editar nombre, precio y stock la tabla refleja los cambios"""
    nombre, _ = producto
    productos.editar(nombre)
    assert productos.titulo().startswith("Editar producto #")
    nuevo = nombre + "-ED"
    productos.llenar(nombre=nuevo, precio="45.75", stock="12")
    productos.guardar()
    _, clase = productos.esperar_mensaje()
    assert clase == "ok"
    cols = productos.datos(nuevo)
    assert cols[3] == "$45.75"
    assert cols[4] == "12"
    productos.esperar_sin_fila(nombre)
    assert productos.titulo() == "Nuevo producto"


def test_editar_con_nombre_vacio(productos, producto):
    """HU-04 | Prueba negativa | Guardar con el nombre vacío se bloquea y no cambia el dato"""
    nombre, _ = producto
    productos.editar(nombre)
    productos.llenar(nombre="")
    productos.guardar()
    assert productos.campo_invalido("nombre", "valueMissing")
    productos.cancelar()
    productos.abrir()
    assert productos.datos(nombre)[3] == "$99.99"


@pytest.mark.parametrize("campo,valor,regla", [
    ("stock", "-1", "rangeUnderflow"),
    ("stock", "1.5", "stepMismatch"),
    ("precio", "-0.01", "rangeUnderflow"),
], ids=["stock_negativo", "stock_decimal", "precio_negativo"])
def test_editar_valores_fuera_de_limite(productos, producto, campo, valor, regla):
    """HU-04 | Prueba de límites | Valores fuera de rango no se guardan al editar"""
    nombre, _ = producto
    productos.editar(nombre)
    productos.llenar(**{campo: valor})
    productos.guardar()
    assert productos.campo_invalido(campo, regla)
    productos.cancelar()
    productos.abrir()
    cols = productos.datos(nombre)
    assert cols[3] == "$99.99"
    assert cols[4] == "7"
