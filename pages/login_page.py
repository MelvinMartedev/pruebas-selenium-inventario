from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import BASE_URL


class LoginPage:
    URL = f"{BASE_URL}/login"

    def __init__(self, driver):
        self.d = driver
        self.wait = WebDriverWait(driver, 8)

    def abrir(self):
        self.d.get(self.URL)
        self.wait.until(EC.presence_of_element_located((By.NAME, "usuario")))

    def llenar(self, usuario, clave):
        for nombre, valor in (("usuario", usuario), ("clave", clave)):
            campo = self.d.find_element(By.NAME, nombre)
            campo.clear()
            campo.send_keys(valor)

    def _boton(self):
        return self.d.find_element(By.CSS_SELECTOR, "form.login button[type='submit']")

    def enviar_sin_esperar(self):
        """Pulsa Entrar. Útil cuando el navegador debe bloquear el envío."""
        self._boton().click()

    def iniciar_sesion(self, usuario, clave):
        """Llena el formulario, pulsa Entrar y espera a que la página recargue."""
        self.llenar(usuario, clave)
        boton = self._boton()
        boton.click()
        self.wait.until(EC.staleness_of(boton))

    def entrar(self, usuario, clave):
        """Login completo con credenciales válidas."""
        self.abrir()
        self.iniciar_sesion(usuario, clave)
        self.wait.until(lambda d: "/login" not in d.current_url)

    def campo_invalido(self, nombre, regla):
        return self.d.execute_script(
            "return document.getElementsByName(arguments[0])[0].validity[arguments[1]]",
            nombre, regla,
        )

    def sesion_activa(self):
        return "Cerrar sesión" in self.d.find_element(By.TAG_NAME, "body").text
