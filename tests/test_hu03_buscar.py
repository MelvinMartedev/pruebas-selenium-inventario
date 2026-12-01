import pytest

from config import nombre_unico

pytestmark = pytest.mark.hu03


def test_buscar_por_nombre(productos, producto):
    """HU-03 | Camino feliz | Buscar por nombre muestra solo el producto buscado"""
    nombre, _ = producto
    productos.buscar(nombre)
    productos.esperar_total_filas(1)
    cols = productos.datos(nombre)
    assert cols[3] == "$99.99"
    assert cols[4] == "7"


def test_buscar_por_categoria(productos, producto):
    """HU-03 | Camino feliz | Buscar por categoría encuentra el producto"""
    nombre, categoria = producto
    productos.buscar(categoria)
    productos.esperar_fila(nombre)
    productos.esperar_total_filas(1)


def test_buscar_texto_inexistente(productos, producto):
    """HU-03 | Prueba negativa | Un texto sin coincidencias muestra 'Sin resultados'"""
    productos.buscar(nombre_unico() + "-no-existe")
    assert productos.sin_resultados() == "Sin resultados"


def test_buscar_caracteres_especiales(productos, producto):
    """HU-03 | Prueba de límites | Comillas, SQL y HTML en el buscador no rompen la tabla"""
    nombre, _ = producto
    for texto in ("'; DROP TABLE productos;--", "<script>alert(1)</script>"):
        productos.buscar(texto)
        assert productos.sin_resultados() == "Sin resultados"
    productos.buscar("")
    productos.esperar_fila(nombre)
