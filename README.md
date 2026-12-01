# Pruebas automatizadas con Selenium — Sistema Inventario

Automatización E2E (Python + Selenium + pytest) de la aplicación **Inventario**: login y CRUD de productos.
Incluye pruebas de camino feliz, negativas y de límites, reporte HTML y captura de pantalla automática por escenario.

## Requisitos
- Python 3.10+
- Google Chrome (Selenium 4 descarga el driver automáticamente)
- La app Inventario corriendo en `http://127.0.0.1:5000`
- Usuario de prueba: `admin` / `admin`

## Instalación
```bash
python -m venv venv
venv\Scripts\activate        # Windows  (Linux/Mac: source venv/bin/activate)
pip install -r requirements.txt
```

## Ejecución
```bash
pytest                       # todas las pruebas (Chrome visible)
pytest -m hu02               # solo una historia (hu01 ... hu05)
```
Sin ventana (headless): `set HEADLESS=1` en CMD, o `$env:HEADLESS=1` en PowerShell, y luego `pytest`.

Otra URL o credenciales: variables de entorno `BASE_URL`, `TEST_USER`, `TEST_PASS`.

## Resultados
- Reporte HTML: `reports/reporte.html` (incluye la captura de cada escenario)
- Capturas sueltas: `reports/screenshots/`

## Estructura
```
conftest.py          fixtures, captura automática y columna de descripción del reporte
config.py            URL, credenciales y prefijo QA- de los datos de prueba
pages/               Page Objects (login y productos)
tests/               5 archivos, uno por historia de usuario (21 escenarios)
docs/historias_de_usuario.md   historias con criterios de aceptación y rechazo
```

## Notas de diseño
- Los datos creados por las pruebas llevan el prefijo `QA-` y se eliminan antes y después de cada prueba, así que no ensucian el inventario.
- Cada escenario es independiente: abre su propio navegador e inicia sesión.
- Las pruebas de límites sobre campos numéricos verifican la validación HTML5 (`min`, `step`, `required`) del formulario.
- No se usa Selenium IDE.
