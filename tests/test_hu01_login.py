import pytest
from selenium.webdriver.common.by import By

from config import CLAVE, USUARIO, BASE_URL
from pages.login_page import LoginPage

pytestmark = pytest.mark.hu01


@pytest.fixture
def login(driver):
    pagina = LoginPage(driver)
    pagina.abrir()
    return pagina


def test_login_exitoso(login, driver):
    """HU-01 | Camino feliz | Credenciales válidas permiten entrar y acceder a /productos"""
    login.iniciar_sesion(USUARIO, CLAVE)
    login.wait.until(lambda d: "/login" not in d.current_url)
    driver.get(f"{BASE_URL}/productos")
    assert "/productos" in driver.current_url
    assert driver.find_element(By.ID, "tabla")
    assert login.sesion_activa()


def test_login_clave_incorrecta(login, driver):
    """HU-01 | Prueba negativa | Una clave incorrecta no inicia sesión"""
    login.iniciar_sesion(USUARIO, "clave-incorrecta")
    assert "/login" in driver.current_url
    assert not login.sesion_activa()


def test_login_campos_vacios(login, driver):
    """HU-01 | Prueba de límites | Con los campos vacíos el navegador bloquea el envío"""
    login.enviar_sin_esperar()
    assert login.campo_invalido("usuario", "valueMissing")
    assert login.campo_invalido("clave", "valueMissing")
    assert "/login" in driver.current_url


def test_login_texto_muy_largo(login, driver):
    """HU-01 | Prueba de límites | Usuario y clave de 300 caracteres son rechazados"""
    login.iniciar_sesion("a" * 300, "b" * 300)
    assert "/login" in driver.current_url
    assert not login.sesion_activa()
