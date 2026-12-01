import sys

from selenium.common.exceptions import NoAlertPresentException, StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import BASE_URL, PREFIJO

TECLA_CTRL = Keys.COMMAND if sys.platform == "darwin" else Keys.CONTROL
FILAS_DATOS = "//tbody[@id='tabla']//tr[not(td[@colspan])]"


class ProductosPage:
    URL = f"{BASE_URL}/productos"

    def __init__(self, driver):
        self.d = driver
        # La tabla se vuelve a dibujar con cada búsqueda: ignoramos elementos 'stale' y reintentamos.
        self.wait = WebDriverWait(driver, 8, ignored_exceptions=(StaleElementReferenceException,))

    # ---------- navegación ----------
    def abrir(self):
        self.d.get(self.URL)
        self.esperar_tabla()

    def esperar_tabla(self):
        self.wait.until(lambda d: d.find_elements(By.CSS_SELECTOR, "#tabla tr"))

    # ---------- formulario ----------
    def llenar(self, nombre=None, categoria=None, precio=None, stock=None):
        for campo, valor in (("nombre", nombre), ("categoria", categoria),
                             ("precio", precio), ("stock", stock)):
            if valor is not None:
                el = self.d.find_element(By.ID, campo)
                el.clear()
                el.send_keys(valor)

    def guardar(self):
        self.d.find_element(By.CSS_SELECTOR, "#form button[type='submit']").click()

    def cancelar(self):
        self.d.find_element(By.ID, "cancelar").click()

    def campo_invalido(self, campo, regla):
        """Consulta la validación HTML5 del campo (valueMissing, rangeUnderflow, stepMismatch...)."""
        return self.d.execute_script(
            "return document.getElementById(arguments[0]).validity[arguments[1]]",
            campo, regla,
        )

    def valor(self, campo):
        return self.d.find_element(By.ID, campo).get_attribute("value")

    def titulo(self):
        return self.d.find_element(By.ID, "titulo").text

    def mensaje_actual(self):
        return self.d.find_element(By.ID, "msg").text.strip()

    def esperar_mensaje(self):
        """Devuelve (texto, clase) del aviso; la clase es 'ok' o 'err'."""
        def leer(d):
            el = d.find_element(By.ID, "msg")
            texto = el.text.strip()
            return (texto, el.get_attribute("class")) if texto else False
        return self.wait.until(leer)

    def esperar_sin_mensaje(self):
        """El aviso se borra solo a los 3 s; así cada prueba empieza sin avisos viejos."""
        self.wait.until(lambda d: d.find_element(By.ID, "msg").text.strip() == "")

    def crear(self, nombre, categoria, precio, stock):
        self.llenar(nombre, categoria, precio, stock)
        self.guardar()
        return self.esperar_mensaje()

    # ---------- tabla ----------
    def filas(self, nombre):
        return self.d.find_elements(
            By.XPATH, f"//tbody[@id='tabla']//tr[td[2][normalize-space()='{nombre}']]")

    def esperar_fila(self, nombre):
        self.wait.until(lambda d: len(self.filas(nombre)) > 0)
        return self.filas(nombre)[0]

    def esperar_sin_fila(self, nombre):
        self.wait.until(lambda d: len(self.filas(nombre)) == 0)

    def datos(self, nombre):
        """Texto de las celdas de la fila del producto (reintenta si la tabla se redibuja)."""
        def leer(d):
            filas = self.filas(nombre)
            if not filas:
                return False
            return [td.text for td in filas[0].find_elements(By.TAG_NAME, "td")]
        return self.wait.until(leer)

    def columnas(self, fila):
        return [td.text for td in fila.find_elements(By.TAG_NAME, "td")]

    def total_filas(self):
        return len(self.d.find_elements(By.XPATH, FILAS_DATOS))

    def esperar_total_filas(self, n):
        self.wait.until(lambda d: self.total_filas() == n)

    def sin_resultados(self):
        def leer(d):
            celdas = d.find_elements(By.CSS_SELECTOR, "#tabla td[colspan]")
            return celdas[0].text if celdas else False
        return self.wait.until(leer)

    def buscar(self, texto):
        campo = self.d.find_element(By.ID, "buscar")
        campo.click()
        campo.send_keys(TECLA_CTRL, "a")
        campo.send_keys(Keys.BACKSPACE)
        if texto:
            campo.send_keys(texto)

    # ---------- acciones por fila ----------
    def _clic_en_fila(self, nombre, css):
        def clic(d):
            filas = self.filas(nombre)
            if not filas:
                return False
            filas[0].find_element(By.CSS_SELECTOR, css).click()
            return True
        self.wait.until(clic)

    def editar(self, nombre):
        self._clic_en_fila(nombre, "button.edit")
        self.wait.until(lambda d: self.valor("id"))

    def eliminar(self, nombre, aceptar=True):
        """Pulsa Eliminar y responde el confirm(). Devuelve el texto del diálogo."""
        self._clic_en_fila(nombre, "button.del")
        alerta = self.wait.until(EC.alert_is_present())
        texto = alerta.text
        alerta.accept() if aceptar else alerta.dismiss()
        return texto

    # ---------- limpieza ----------
    def limpiar_datos_de_prueba(self):
        """Borra todo producto cuyo nombre empiece por el prefijo QA-."""
        try:
            try:
                self.d.switch_to.alert.dismiss()
            except NoAlertPresentException:
                pass
            self.abrir()
            xpath = (f"//tbody[@id='tabla']//tr[starts-with("
                     f"normalize-space(td[2]),'{PREFIJO}')]")
            for _ in range(50):
                filas = self.d.find_elements(By.XPATH, xpath)
                if not filas:
                    break
                fila = filas[0]
                fila.find_element(By.CSS_SELECTOR, "button.del").click()
                self.wait.until(EC.alert_is_present()).accept()
                self.wait.until(EC.staleness_of(fila))
        except Exception:
            pass  # la limpieza nunca debe tumbar una prueba
