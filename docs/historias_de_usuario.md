# Historias de usuario — Sistema Inventario

Épica sugerida para Jira: **Pruebas automatizadas del sistema Inventario**.
Crea una historia por cada sección, pega "Descripción" y los criterios en el cuerpo de la historia,
y añade el campo "Casos de prueba" con los nombres de los tests.

---

## HU-01 · Iniciar sesión

**Descripción:** Como usuario del sistema, quiero iniciar sesión con mi usuario y contraseña, para acceder a la gestión de productos.

**Criterios de aceptación**
- **CA-01.1** Dado que estoy en `/login`, cuando ingreso `admin` / `admin` y pulso *Entrar*, entonces salgo de la pantalla de login, veo la barra con mi usuario y *Cerrar sesión*, y puedo abrir `/productos`.

**Criterios de rechazo**
- **CR-01.1** Si la contraseña es incorrecta, el sistema no inicia sesión y permanece en `/login`.
- **CR-01.2** Si dejo usuario o contraseña vacíos, el formulario no se envía (campo obligatorio) y permanezco en `/login`.
- **CR-01.3** Si ingreso usuario y contraseña de 300 caracteres, el sistema los rechaza y no se inicia sesión.

**Casos de prueba automatizados** (`tests/test_hu01_login.py`)
`test_login_exitoso` (camino feliz) · `test_login_clave_incorrecta` (negativa) · `test_login_campos_vacios` y `test_login_texto_muy_largo` (límites)

---

## HU-02 · Crear producto

**Descripción:** Como usuario autenticado, quiero registrar un producto con nombre, categoría, precio y stock, para mantener el inventario actualizado.

**Criterios de aceptación**
- **CA-02.1** Dado que estoy en `/productos`, cuando completo nombre, categoría, precio (≥ 0) y stock entero (≥ 0) y pulso *Guardar*, entonces veo un mensaje de éxito y el producto aparece en la tabla con su precio en formato `$0.00`.
- **CA-02.2** Precio `0` y stock `0` son valores válidos (límite inferior).

**Criterios de rechazo**
- **CR-02.1** Si el formulario está vacío, no se envía y no se crea ningún producto.
- **CR-02.2** Si el precio es negativo (por ejemplo `-0.01`), el producto no se guarda.
- **CR-02.3** Si el nombre tiene 255 caracteres, el sistema responde con un mensaje controlado (éxito o error), sin romper la pantalla.

**Casos de prueba automatizados** (`tests/test_hu02_crear.py`)
`test_crear_producto_valido` (camino feliz) · `test_crear_con_campos_vacios` (negativa) · `test_crear_precio_y_stock_en_cero`, `test_crear_precio_negativo`, `test_crear_nombre_muy_largo` (límites)

---

## HU-03 · Consultar y buscar productos

**Descripción:** Como usuario autenticado, quiero ver la lista de productos y buscarlos por nombre o categoría, para encontrar rápido lo que necesito.

**Criterios de aceptación**
- **CA-03.1** La tabla muestra ID, nombre, categoría, precio y stock de cada producto.
- **CA-03.2** Al escribir en el buscador, la tabla se filtra por nombre o por categoría.

**Criterios de rechazo**
- **CR-03.1** Si el texto no coincide con ningún producto, la tabla muestra "Sin resultados".
- **CR-03.2** Si busco con caracteres especiales (comillas, SQL, HTML), el sistema no falla ni ejecuta código, y los datos siguen intactos al limpiar la búsqueda.

**Casos de prueba automatizados** (`tests/test_hu03_buscar.py`)
`test_buscar_por_nombre`, `test_buscar_por_categoria` (camino feliz) · `test_buscar_texto_inexistente` (negativa) · `test_buscar_caracteres_especiales` (límites)

---

## HU-04 · Editar producto

**Descripción:** Como usuario autenticado, quiero modificar los datos de un producto existente, para corregir o actualizar su información.

**Criterios de aceptación**
- **CA-04.1** Al pulsar *Editar*, el formulario carga los datos del producto y el título cambia a "Editar producto #ID".
- **CA-04.2** Al guardar cambios válidos, veo un mensaje de éxito, la tabla refleja los nuevos valores y el formulario vuelve a "Nuevo producto".

**Criterios de rechazo**
- **CR-04.1** Si dejo el nombre vacío, no se guarda y el dato original no cambia.
- **CR-04.2** Si el stock es negativo o decimal, o el precio es negativo, no se guarda y el dato original no cambia.

**Casos de prueba automatizados** (`tests/test_hu04_editar.py`)
`test_editar_producto_valido` (camino feliz) · `test_editar_con_nombre_vacio` (negativa) · `test_editar_valores_fuera_de_limite` con 3 variantes: stock negativo, stock decimal y precio negativo (límites)

---

## HU-05 · Eliminar producto

**Descripción:** Como usuario autenticado, quiero eliminar un producto con confirmación previa, para retirar del inventario lo que ya no se usa sin borrar por accidente.

**Criterios de aceptación**
- **CA-05.1** Al pulsar *Eliminar*, el sistema pregunta "¿Eliminar este producto?"; si acepto, veo un mensaje de éxito y la fila desaparece de la tabla.

**Criterios de rechazo**
- **CR-05.1** Si cancelo la confirmación, el producto permanece en la tabla y no aparece ningún mensaje de borrado.
- **CR-05.2** Si elimino la única fila visible de un filtro, la tabla muestra "Sin resultados" sin errores.

**Casos de prueba automatizados** (`tests/test_hu05_eliminar.py`)
`test_eliminar_producto_confirmando` (camino feliz) · `test_eliminar_cancelando_confirmacion` (negativa) · `test_eliminar_unica_fila_de_un_filtro` (límites)
