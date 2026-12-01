import time

import pytest

pytestmark = pytest.mark.hu05


def test_eliminar_producto_confirmando(productos, producto):
    """HU-05 | Camino feliz | Aceptar la confirmación elimina el producto"""
    nombre, _ = producto
    texto = productos.eliminar(nombre, aceptar=True)
    assert texto == "¿Eliminar este producto?"
    _, clase = productos.esperar_mensaje()
    assert clase == "ok"
    productos.esperar_sin_fila(nombre)


def test_eliminar_cancelando_confirmacion(productos, producto):
    """HU-05 | Prueba negativa | Cancelar la confirmación conserva el producto"""
    nombre, _ = producto
    productos.eliminar(nombre, aceptar=False)
    time.sleep(1)  # margen para comprobar que NO ocurre ningún borrado
    assert productos.mensaje_actual() == ""
    assert len(productos.filas(nombre)) == 1


def test_eliminar_unica_fila_de_un_filtro(productos, producto):
    """HU-05 | Prueba de límites | Al borrar la última fila visible aparece 'Sin resultados'"""
    nombre, _ = producto
    productos.buscar(nombre)
    productos.esperar_total_filas(1)
    productos.eliminar(nombre, aceptar=True)
    assert productos.sin_resultados() == "Sin resultados"
