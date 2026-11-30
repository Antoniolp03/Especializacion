import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Boletín 1 · NumPy: arrays, formas y operaciones

    **Machine Learning · Unidad 1 · Capítulo 1.4**

    Este boletín tiene **10 ejercicios** y sigue el orden del capítulo, con el caso
    conductor de TechShop:

    | Bloque | Ejercicios | Tema |
    |---|---|---|
    | 1 · Forma y tipo | 1 a 3 | dimensiones, `shape`, `dtype`, creación de arrays y construcción de `X` e `y` |
    | 2 · Seleccionar y operar | 4 a 6 | indexación, operaciones vectorizadas y máscaras booleanas |
    | 3 · Estadística y datos incompletos | 7 y 8 | `axis`, orden, percentiles, `NaN`, copias y vistas |
    | 4 · Hacia el modelo | 9 y 10 | *broadcasting*, distancias, simulación reproducible y predicción con `X @ w` |

    La dificultad **sube de forma gradual**: los ejercicios 1 a 3 son básicos y
    el 10 integra casi todo lo anterior.
    """)
    return


@app.cell
def _():
    # Rellena tus datos antes de empezar.
    alumno = "Antonio López Pina"
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Cómo trabajar con este boletín

    **Estructura de cada ejercicio.**

    1. Una celda con el **enunciado**.
    2. Una celda de **código** con los datos ya escritos y huecos para tu solución.
       Escribe tu código debajo de cada apartado.
    3. Una celda **«Tu respuesta»**: es texto en Markdown. Haz **doble clic**
       sobre ella para editarla y escribe tu explicación.

    **Reglas de marimo que debes conocer.**

    - En marimo **un nombre solo puede crearse en una celda**: eso incluye
      variables, variables de un `for`, funciones y las importaciones. Si dos
      celdas crean el mismo nombre, marimo marca un error. La solución es usar
      nombres distintos en cada ejercicio o empezar el nombre por `_`
      (`_columna`), que lo deja como privado de esa celda.
    - **No modifiques** los arrays de datos que aparecen al principio de cada
      celda, salvo que el enunciado lo pida. Cuando necesites cambiar uno,
      trabaja sobre una **copia** (`.copy()`).
    - Muestra los resultados con `print()`. Aparecen en la salida de la celda.
    - Las operaciones deben ser **vectorizadas**: sin bucles de Python sobre los
      elementos de un array, salvo que el enunciado lo pida.
    - Cuando el enunciado pida **comprobar** algo, hazlo con `assert` o con
      `np.allclose`; no basta con mirar los números a ojo.
    - La **primera celda** (`import marimo as mo`) es necesaria para que
      funcionen las celdas de texto: no la borres ni la modifiques.
    - Antes de entregar, comprueba que **no queda ninguna celda con error**.

    **Qué se valora.** Cada ejercicio puntúa sobre 1 punto. Se valora que el
    resultado sea correcto, que el código esté **comentado y sea legible**
    (nombres descriptivos) y que **justifiques** las decisiones en las celdas
    «Tu respuesta». Un resultado correcto sin explicación no obtiene la
    puntuación completa.

    **Un hábito que te ayudará.** Antes de ejecutar una celda, **predice en voz
    alta la `shape`** de cada resultado. Casi todos los errores de NumPy y de
    scikit-learn se resuelven mirando las formas.

    **Entrega.** Guarda el archivo y entrégalo en la tarea correspondiente de Moodle.

    **Ampliaciones.** Los apartados marcados como *Ampliación (opcional)* no son
    necesarios para entregar el boletín.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Importaciones

    No modifiques esta celda salvo para **añadir** importaciones.
    """)
    return


@app.cell
def _():
    import time

    import numpy as np

    return np, time


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Bloque 1 · Forma y tipo

    ## Ejercicio 1 · Radiografía de arrays

    *Nivel: básico · Capítulo 1.4 · sección 2*

    Antes de que un modelo reciba datos, hay que saber **qué estructura** son:
    ¿un número, una lista, una tabla, un montón de tablas? Para el equipo de
    TechShop se han preparado siete arrays. Antes de ejecutar nada, **intenta
    predecir** su `shape`.

    **Se pide:**

    1. Con un bucle sobre el diccionario `arrays_ej1`, imprime **una línea por
       array** con este formato (con los valores reales):
       `nombre: ndim=…, shape=…, size=…, dtype=…`.
    2. Comprueba con `assert` que `ventas_tensor.size` es igual al producto de los
       números de su `shape` (`4 * 7 * 3`).
    3. Muestra `columna_vector`, `columna_matriz` y `fila_matriz`. Observa que
       los tres contienen números de una sola «línea», pero no son lo mismo.

    En «Tu respuesta»: completa la tabla y contesta las preguntas.
    """)
    return


@app.cell
def _(np):
    # Datos del ejercicio (no los modifiques)
    precio_producto = np.array(24.90)
    visitas_semana = np.array([120, 250, 80, 300])
    tabla_producto = np.array([[120, 4.2], [250, 4.8], [80, 2.5]])
    ventas_tensor = np.zeros((4, 7, 3))  # 4 productos × 7 días × 3 medidas
    columna_vector = tabla_producto[:, 0]
    columna_matriz = tabla_producto[:, [0]]
    fila_matriz = np.array([[1, 2, 3]])

    arrays_ej1 = {
        "precio_producto": precio_producto,
        "visitas_semana": visitas_semana,
        "tabla_producto": tabla_producto,
        "ventas_tensor": ventas_tensor,
        "columna_vector": columna_vector,
        "columna_matriz": columna_matriz,
        "fila_matriz": fila_matriz,
    }

    # 1. Una línea por array
    for clave, valor in arrays_ej1.items():
        print(f"Nombre: {clave}, ndim = {valor.ndim}, shape = {valor.shape}, size = {valor.size}, dtype = {valor.dtype}")

    # 2. size = producto de los números de shape
    try:
        assert ventas_tensor.size == (4 * 7 * 3), "El tamaño debería de ser equivalente a (4 * 7 * 3)"
        print("La comprobación pasa")

    except AssertionError as error:
        print(f"Ha ocurrido un error de tipo: {error}")

    # 3. Los tres «de una línea»
    print(columna_vector)
    print(columna_matriz)
    print(fila_matriz)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    Clasifica cada array como **escalar, vector, matriz o tensor** y di en una
    frase qué representa en TechShop:

    | Array | Tipo | Qué representa |
    |---|---|---|
    | `precio_producto` | Escalar | Un valor único estático, concretamente el precio de venta de un artículo individual. |
    | `visitas_semana` | Vector | Una serie unidimensional de datos, como el registro de visitas acumuladas por diferentes productos o en distintos días. |
    | `tabla_producto` | Matriz | Una tabla de datos estructurada donde cada fila es un producto y las columnas son sus distintas características. |
    | `ventas_tensor` | Tensor | Un cubo de datos multidimensional que cruza 3 variables simultáneamente: 4 productos, a lo largo de 7 días, midiendo 3 métricas diferentes. |
    | `columna_vector` | Vector | Una única columna de datos extraída de la tabla, aplanada como una lista simple. |
    | `columna_matriz` | Matriz | La misma columna extraída de la tabla, pero manteniendo su estructura bidimensional original para poder operar matemáticamente con ella. |
    | `fila_matriz` | Matriz | Un único registro que mantiene la estructura de matriz bidimensional. |

    **Preguntas.**

    1. ¿Por qué `tabla_producto` es `float64` si las visitas son enteros?

    Porque los arrays de NumPy solo pueden guardar un único tipo de dato a la vez. Como la columna de valoraciones tiene decimales, NumPy convierte automáticamente las visitas a decimales para no perder esa información.

    2. De `columna_vector` y `columna_matriz`, ¿cuál pasarías a scikit-learn como
       `X` con una sola característica y cuál como `y`? ¿Por qué?

    Pasaría columna_matriz como X porque Scikit-learn exige que X sea una estructura de dos dimensiones, es decir, una matriz. Pasaría columna_vector como y porque Scikit-learn exige que la etiqueta a predecir sea una estructura plana de una sola dimensión.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 2 · Tipos de datos: ni todo es `float64` ni todo cabe

    *Nivel: básico · Capítulo 1.4 · secciones 3.1 a 3.3*

    Un array guarda **un solo tipo** (`dtype`). Eso lo hace rápido, pero trae dos
    sorpresas: NumPy convierte tipos sin avisar y los enteros pequeños **se
    desbordan** sin dar error.

    **Se pide:**

    1. Crea un array con `mezcla_numeros` y otro con `mezcla_con_texto`. Muestra
       cada array y su `dtype`.
    2. Convierte `valoraciones_decimales` a enteros con `astype(int)` y muestra el
       resultado. Después hazlo **bien**: redondea primero y convierte después.
       Muestra los dos resultados.
    3. Suma `50` a `stock_almacen` (un array de `int8`) y muestra el resultado.
       Después corrige el problema convirtiendo antes a `int64` y vuelve a
       sumar.
    4. Crea con funciones de NumPy (sin escribir los valores a mano) y muestra
       `shape` y `dtype` de cada uno:
       - cinco precios **equiespaciados** de 10 a 50 (ambos incluidos);
       - una matriz de ceros decimales de 3 filas × 4 columnas;
       - la matriz identidad de 3 × 3;
       - los enteros 0, 25, 50 y 75.

    En «Tu respuesta»: explica por qué mezclar un texto convierte todo el array
    en texto, y por qué el apartado 3 es peligroso aunque no dé ningún error.
    Explica también qué error daría `np.zeros(3, 4)` y cómo se escribe bien. (No
    ejecutes esa línea.)
    """)
    return


@app.cell
def _(np):
    # Datos del ejercicio (no los modifiques)
    mezcla_numeros = [3, 4.5, 7]
    mezcla_con_texto = [3, 4.5, "7"]
    valoraciones_decimales = np.array([4.8, 2.6, 3.9, 4.2])
    stock_almacen = np.array([100, 120, 90], dtype=np.int8)

    # 1. Mezcla de tipos
    arr_mezcla_numeros = np.array(mezcla_numeros)
    arr_mezcla_con_texto = np.array(mezcla_con_texto)
    print(f"Array números: {arr_mezcla_numeros}, dtype = {arr_mezcla_numeros.dtype}")
    print(f"Array texto: {arr_mezcla_con_texto}, dtype = {arr_mezcla_con_texto.dtype}")

    # 2. Decimales a enteros: truncar frente a redondear
    int_valoraciones_decimales = valoraciones_decimales.astype(int)
    print(int_valoraciones_decimales)

    int_round_valoraciones_decimales = np.round(valoraciones_decimales).astype(int)
    print(int_round_valoraciones_decimales)

    # 3. Desbordamiento
    print(stock_almacen + 50)

    stock_almacen_int64 = stock_almacen.astype(np.int64)
    print(stock_almacen_int64 + 50)


    # 4. Funciones de creación
    equiespaciados_10_50 = np.linspace(10, 50, 5)
    matriz_de_ceros_decimales = np.zeros((3, 4))
    matriz_identidad = np.eye(3)
    matriz_enteros = np.arange(0, 100, 25)

    print(f"Equiespaciados de 10 a 50-> shape = {equiespaciados_10_50.shape}, dtype = {equiespaciados_10_50.dtype}")
    print(f"Matriz de ceros decimales -> shape = {matriz_de_ceros_decimales.shape}, dtype = {matriz_de_ceros_decimales.dtype}")
    print(f"Matriz identidad -> shape = {matriz_identidad.shape}, dtype = {matriz_identidad.dtype}")
    print(f"Matriz enteros -> shape = {matriz_enteros.shape}, dtype = {matriz_enteros.dtype}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    Si añadimos un valor de texto a un array, el array completo pasa a ser de tipo de texto ya que el array únicamente puede ser un único tipo de dato, por lo tanto, un texto no puede ser un tipo int o float, en cambio, un número si podría llegar a ser una cadena de caracteres.

    En el apartado 3, la acción que hacemos es peligrosa ya que cuando sumamos 50, alcanzamos el límite del tipo que tenía, en este caso int8, por lo tanto continuó sumando desde el primer número disponible, es decir, desde los números negativos, esto puede generar stock negativo en el futuro.

    La función np.zeros(3, 4) daría un error de tipo TypeError ya que para poder crear una matriz, tenemos que añadir los valores con forma de tupla, es decir, np.zeros((3, 4)).
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 3 · Construir `X` e `y`

    *Nivel: básico · Capítulo 1.4 · secciones 4 y 5*

    scikit-learn (Unidad 3) exige que las características sean una **matriz `X` de
    forma `(n, p)`** (`n` observaciones, `p` características) y el objetivo, un
    **vector `y` de forma `(n,)`**. Casi todos los errores de principiante son de
    forma. Vas a prepararlas a mano.

    **Se pide:**

    1. Construye `X` con `np.column_stack` a partir de `visitas`, `valoraciones` y
       `precios`, e `y` a partir de `unidades`. Muestra `shape` y `dtype` de cada
       uno. Comprueba con `assert` que `X` es 2D, que `y` es 1D y que tienen el
       **mismo número de filas**.
    2. Prepara una `X` con **una sola característica** (solo `visitas`) de forma
       `(8, 1)` de dos maneras distintas. Muestra también `visitas` tal cual y
       `visitas.reshape(1, -1)`, y escribe sus tres `shape`.
    3. `tensor_ventas` guarda, para cada uno de los 8 productos, 7 días × 2 medidas
       (unidades y devoluciones). Conviértelo en una **matriz con una fila por
       producto** usando `reshape` y el comodín `-1`. Comprueba con
       `np.array_equal` que la fila 0 de la matriz es `tensor_ventas[0].ravel()`.
    4. Haz ahora `tensor_ventas.reshape(7, -1)`. Muestra su `shape` y comprueba (de
       nuevo con `np.array_equal`) si su fila 0 coincide con
       `tensor_ventas[0].ravel()`.

    En «Tu respuesta»: ¿qué mensaje daría scikit-learn si le pasaras `visitas`
    de forma `(8,)` como `X`, y cómo se arregla? ¿Por qué el apartado 4 **no da
    error** aunque esté mal?
    """)
    return


@app.cell
def _(np):
    # Datos del ejercicio (no los modifiques)
    visitas = np.array([120, 250, 80, 300, 170, 210, 95, 140])
    valoraciones = np.array([4.2, 4.8, 2.5, 4.9, 3.1, 4.4, 3.6, 3.9])
    precios = np.array([43.96, 186.45, 59.90, 312.00, 27.50, 94.38, 120.00, 35.25])
    unidades = np.array([90, 150, 40, 210, 100, 130, 55, 85])
    # (producto, día, medida): números consecutivos para poder ver el orden
    tensor_ventas = np.arange(8 * 7 * 2).reshape(8, 7, 2)

    # 1. X e y
    x = np.column_stack([visitas, valoraciones, precios])
    y = unidades

    print(f"x -> shape = {x.shape}, dtype = {x.dtype}")
    print(f"y -> shape = {y.shape}, dtype = {y.dtype}")

    try:
        assert x.ndim == 2, "x debería de ser 2D"
        assert y.ndim == 1, "y debería de ser 1D"
        assert x.shape[0] == y.shape[0], "x debería de tener el mismo número de filas que y"

        print("Todas las comprobaciones pasan")

    except AssertionError as error:
        print(f"Ha ocurrido un error de tipo: {error}")

    # 2. Una sola característica
    x_visitas_1 = np.column_stack([visitas])
    x_visitas_2 = visitas.reshape(8, 1)

    visitas_fila = visitas.reshape(1, -1)

    print("visitas:", visitas, "-> shape:", visitas.shape)
    print("x_visitas_1 -> shape:", x_visitas_1.shape)
    print("x_visitas_2 -> shape:", x_visitas_2.shape)
    print("visitas_fila:", visitas_fila, "-> shape:", visitas_fila.shape)

    # 3. De tensor a matriz, una fila por producto
    matriz_tensor_ventas = tensor_ventas.reshape(8, -1)

    print(np.array_equal(matriz_tensor_ventas[0], tensor_ventas[0].ravel()))

    # 4. El reshape que no avisa
    nuevo_tensor_ventas = tensor_ventas.reshape(7, -1)

    print(nuevo_tensor_ventas.shape, np.array_equal(nuevo_tensor_ventas[0], tensor_ventas[0].ravel()))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    Scikit-learn lanzará un ValueError: Expected 2D array, got 1D array instead, porque siempre exige una matriz bidimensional de observaciones por características. Se arregla transformando la lista en una tabla de una sola columna.

    El apartado 4 no da error porque reshape solo comprueba que el número total de elementos sea compatible, sin entender el significado de cada eje.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Bloque 2 · Seleccionar y operar

    ## Ejercicio 4 · Elegir datos con índices y *slicing*

    *Nivel: medio · Capítulo 1.4 · sección 6*

    La matriz `unidades_mensuales` guarda las unidades vendidas por TechShop:
    **una fila por producto** y **una columna por mes** (de enero a junio). Los
    nombres de los productos están en el vector `productos_nombres`, en el mismo
    orden que las filas.

    **Se pide**, con índices (sin bucles):

    1. Muestra las ventas del **monitor en marzo**, las ventas de **todos los
       productos en junio** (última columna, con índice negativo) y la **fila
       completa del portátil**.
    2. Con *slicing*, muestra la submatriz de los **tres primeros productos** y
       los **tres últimos meses**, y la de **todos los productos en los meses
       alternos** (enero, marzo y mayo). Escribe la `shape` de cada una.
    3. Con una **lista de índices**, muestra las ventas completas de teclado, hub
       y ratón (filas 0, 4 y 5) y, usando la misma lista, sus nombres.
    4. Trabajando sobre una **copia**, corrige los datos: el hub vendió **240** en
       abril (no 230) y el portátil vendió **24** en enero (no 20). Muestra las
       dos filas corregidas y comprueba que `unidades_mensuales` **no ha
       cambiado**.
    5. Muestra la `shape` de `unidades_mensuales[:, 1]`, de
       `unidades_mensuales[:, [1]]`, de `unidades_mensuales[1]` y de
       `unidades_mensuales[1:2]`.

    En «Tu respuesta»: ¿incluye `unidades_mensuales[1:4]` la fila 4? ¿Qué
    diferencia hay entre `[:, 1]` y `[:, [1]]`, y cuándo necesitarías cada una?
    """)
    return


@app.cell
def _(np):
    # Datos del ejercicio (no los modifiques)
    productos_nombres = np.array(["teclado", "monitor", "webcam", "portátil", "hub", "ratón"])
    #                              ene  feb  mar  abr  may  jun
    unidades_mensuales = np.array([
        [120, 135, 150, 110, 160, 180],   # teclado
        [ 40,  38,  45,  50,  52,  60],   # monitor
        [ 75,  80,  70,  95,  90, 100],   # webcam
        [ 20,  25,  22,  30,  28,  35],   # portátil
        [200, 190, 210, 230, 220, 250],   # hub
        [150, 160, 155, 170, 185, 190],   # ratón
    ])

    # 1. Elementos, columna y fila
    print(f"Ventas del monitor en marzo -> {unidades_mensuales[1,2]}")
    print(f"Ventas de todos los productos en junio -> {unidades_mensuales[:,-1]}")
    print(f"Fila completa del portátil -> {unidades_mensuales[3]}")

    # 2. Submatrices con slicing
    submatriz_1 = unidades_mensuales[:-3, 3:6]
    submatriz_2 = unidades_mensuales[:, ::2]

    print(f"Submatriz 1 (shape={submatriz_1.shape}):\n{submatriz_1}")
    print(f"Submatriz 2 (shape={submatriz_2.shape}):\n{submatriz_2}")
    # 3. Lista de índices
    lista_indices = [0, 4, 5]

    print(f"Lista índice ventas -> {unidades_mensuales[lista_indices]}")
    print(f"Lista índice nombre -> {productos_nombres[lista_indices]}")

    # 4. Corregir sobre una copia
    copia_unidades_mensuales = unidades_mensuales.copy()

    copia_unidades_mensuales[4, 3] = 240
    copia_unidades_mensuales[3, 0] = 24

    print(f"Fila hub cambiada -> {copia_unidades_mensuales[4]}")
    print(f"Fila portátil cambiada -> {copia_unidades_mensuales[3]}")
    print(f"Array original sin cambiar -> {unidades_mensuales}")

    assert unidades_mensuales[4, 3] == 230 and unidades_mensuales[3, 0] == 20, "El original ha cambiado"

    # 5. Formas
    print(f"shape = {unidades_mensuales[:, 1].shape}")
    print(f"shape = {unidades_mensuales[:, [1]].shape}")
    print(f"shape = {unidades_mensuales[1].shape}")
    print(f"shape = {unidades_mensuales[1:2].shape}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    La fila 4 no se incluye en unidades_mensuales[1:4] ya que solo llega hasta la 3. La diferencia entre [:, 1] y [:, [1]] está en la dimensión resultante, ya que el primero devuelve un vector 1D y el segundo devuelve una matriz 2D. Podemos usar [:, 1] cuando queramos calcular métricas simples de esa columna, en cuanto a [:, [1]], es más conveniente usarlo para scikit-learn.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 5 · Operaciones vectorizadas y rendimiento

    *Nivel: medio · Capítulo 1.4 · secciones 1 y 7*

    Vectorizar es aplicar una operación a **todo el array a la vez**, sin bucle de
    Python. Es más corto, más legible y mucho más rápido. Lo comprobarás con tus
    propias medidas.

    **Se pide**, sin bucles en los apartados 1 a 3:

    1. Con los arrays `precios_prod`, `costes_prod` y `unidades_prod`, calcula:
       - `importes`: el importe vendido de cada producto;
       - `precios_iva`: el precio con un 21 % de IVA, redondeado a 2 decimales;
       - `margen_pct`: el margen sobre el precio, en porcentaje y con 1 decimal
         (`(precio − coste) / precio · 100`).
       Muestra los tres.
    2. Los descuentos que han pedido los comerciales están en `descuentos_pedidos`
       (en %). La política de TechShop **no permite más de un 30 %**: usa
       `np.clip` para limitarlos (y que ninguno sea negativo). Calcula también el
       `np.log` de los `importes`, redondeado a 2 decimales. Muestra ambos.
    3. Calcula el importe con IVA de dos formas: `(precios_prod * 1.21) *
       unidades_prod` y `precios_prod * (unidades_prod * 1.21)`. Compara los dos
       resultados primero con `==` (usa `.all()`) y después con `np.allclose`.
       Muestra qué elementos difieren con `==`.
    4. **Rendimiento.** Con `precios_millon` (un millón de precios) y su versión en
       lista `lista_millon`, calcula el precio con IVA (×1.21) de dos formas:
       con una *list comprehension* y con una operación vectorizada. Mide el
       tiempo de cada una con `time.perf_counter()` y muestra los dos tiempos en
       milisegundos y cuántas veces es más rápida la de NumPy. Comprueba con
       `np.allclose` que los dos resultados coinciden.

    En «Tu respuesta»: ¿por qué la versión de NumPy es más rápida? ¿Por qué
    `==` falla en el apartado 3 aunque las dos fórmulas sean matemáticamente
    iguales? Y ¿en qué situación **no** compensa vectorizar?
    """)
    return


@app.cell
def _(np, time):
    # Datos del ejercicio (no los modifiques)
    precios_prod = np.array([43.96, 186.45, 59.90, 312.00, 27.50, 94.38])
    costes_prod = np.array([30.00, 140.00, 41.50, 250.00, 18.20, 70.00])
    unidades_prod = np.array([90, 150, 40, 210, 100, 130])
    descuentos_pedidos = np.array([5, 12, 40, 0, 22, 35])
    precios_millon = np.random.default_rng(0).uniform(5, 500, size=1_000_000)
    lista_millon = precios_millon.tolist()

    # 1. Importes, precio con IVA y margen
    importes = precios_prod * unidades_prod
    precios_iva = np.round(precios_prod * 1.21, 2)
    margen_pct = np.round((precios_prod - costes_prod) / precios_prod * 100, 1)

    print(f"Importes -> {importes}")
    print(f"Precios con iva -> {precios_iva}")
    print(f"Margen -> {margen_pct}")

    # 2. Limitar descuentos y logaritmo
    descuentos_pedidos_limitado = np.clip(descuentos_pedidos, 0, 30)
    log_importes = np.round(np.log(importes), 2)

    print(f"Descuentos -> {descuentos_pedidos_limitado}")
    print(f"Importes -> {log_importes}")

    # 3. Comparar decimales
    iva_importe_1 = (precios_prod * 1.21) * unidades_prod
    iva_importe_2 = precios_prod * (unidades_prod * 1.21)

    print((iva_importe_1 == iva_importe_2).all())
    print(np.allclose(iva_importe_1, iva_importe_2))

    difieren = iva_importe_1 != iva_importe_2
    print("Índices que difieren:", np.where(difieren)[0])


    # 4. Bucle frente a vectorización
    t0 = time.perf_counter()
    res_lista = [p * 1.21 for p in lista_millon]
    t_lista_ms = (time.perf_counter() - t0) * 1000

    t0 = time.perf_counter()
    res_numpy = precios_millon * 1.21
    t_numpy_ms = (time.perf_counter() - t0) * 1000

    print(f"List comprehension -> {t_lista_ms:.2f} ms")
    print(f"Vectorizado:  {t_numpy_ms:.2f} ms")
    print(f"NumPy es {t_lista_ms / t_numpy_ms:.1f} veces más rápido")
    print(f"Coinciden: -> {np.allclose(res_lista, res_numpy)}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    NumPy es más rápido porque guarda todos los números seguidos en memoria con el mismo tipo y hace el cálculo en C, mientras que Python recorre objetos sueltos uno a uno comprobando su tipo en cada vuelta.

    El operador == falla porque los ordenadores aproximan los decimales en binario, cambiar el orden de los paréntesis altera el redondeo intermedio y genera una diferencia minúscula que == rechaza, pero np.allclose acepta.

    No compensa vectorizar cuando hay muy pocos datos, cuando cada paso depende del resultado anterior o cuando la operación crea arrays intermedios que saturan la memoria RAM.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 6 · Máscaras booleanas: filtrar, contar y modificar

    *Nivel: medio · Capítulo 1.4 · sección 8*

    Una **máscara** es un array de `True`/`False` que se usa para seleccionar los
    elementos que cumplen una condición. Es la herramienta con la que filtrarás
    observaciones en todo el curso. Aquí tienes 40 productos con sus visitas,
    valoración y unidades vendidas. Cuidado: la captura de valoraciones tiene
    **errores** (valores mayores que 5).

    **Se pide:**

    1. Crea la máscara `populares` (más de **250 visitas**). Muestra cuántos
       productos hay y qué porcentaje del catálogo representan (con un decimal),
       **sin bucles**: usa las propiedades de la máscara.
    2. Crea la máscara `trampa`: populares **y** con valoración **menor que 3.0**
       (mucho tráfico, mala reputación). Muestra cuántos son y las **posiciones**
       en que están (`np.flatnonzero`).
    3. Filtra **`X` e `y` con la misma máscara** `populares` y comprueba con
       `assert` que siguen alineadas. Muestra las unidades medias de los
       populares y del resto (`~populares`), con un decimal.
    4. Cuenta cuántas valoraciones son **mayores que 5**. Sobre una **copia** de
       las valoraciones, ponlas a `5.0` modificando con la máscara y comprueba
       que el máximo es ahora `5.0` y que el array original no ha cambiado.
    5. Con `np.where`, crea un vector de etiquetas: `"alta"` si las unidades
       superan la **mediana** de las unidades y `"baja"` en caso contrario.
       Muestra cuántas de cada tipo hay.

    En «Tu respuesta»: ¿por qué `(visitas_cat > 250) and (valoraciones_cat < 3.0)` da error y
    cómo se escribe bien? ¿Qué ocurriría si filtraras `X` pero no `y`?
    """)
    return


@app.cell
def _(np):
    # Datos del ejercicio (no los modifiques)
    _rng = np.random.default_rng(11)
    visitas_cat = _rng.integers(50, 400, size=40)
    valoraciones_cat = np.round(_rng.uniform(2.0, 5.0, size=40), 1)
    unidades_cat = np.round(0.25 * visitas_cat + 12 * valoraciones_cat + _rng.normal(0, 8, size=40)).astype(int)
    valoraciones_cat[[5, 17, 30]] = [5.7, 6.2, 5.3]   # errores de captura
    X_cat = np.column_stack([visitas_cat, valoraciones_cat])
    y_cat = unidades_cat

    # 1. Populares
    populares = visitas_cat > 250
    print(f"Populares -> productos = {populares.sum()}, porcentaje = {populares.mean() * 100:.1f}")

    # 2. Mucho tráfico y mala valoración
    trampa = populares & (valoraciones_cat < 3)
    print(f"Trampa -> cantidad = {trampa.sum()}, posiciones = {np.flatnonzero(trampa)}")

    # 3. Filtrar X e y con la misma máscara
    X_pop = X_cat[populares]
    y_pop = y_cat[populares]

    assert X_pop.shape[0] == y_pop.shape[0], "X e y deberían seguir alineadas"
    print(f"Alineadas -> X_pop = {X_pop.shape}, y_pop = {y_pop.shape}")
    print(f"Unidades medias -> populares = {y_pop.mean():.1f}, resto = {y_cat[~populares].mean():.1f}")

    # 4. Corregir valoraciones fuera de rango en una copia
    fuera_rango = valoraciones_cat > 5
    print(f"Valoraciones > 5 = {fuera_rango.sum()}")

    val_limpias = valoraciones_cat.copy()
    val_limpias[val_limpias > 5] = 5.0

    assert val_limpias.max() == 5.0, "El máximo corregido debería ser 5.0"
    assert valoraciones_cat.max() > 5.0, "El array original no debería haber cambiado"
    print(f"Máximo copia -> {val_limpias.max()}, array original {valoraciones_cat}")

    # 5. Etiquetas con np.where
    etiquetas = np.where(unidades_cat > np.median(unidades_cat), "alta", "baja")
    print(f"Etiquetas -> alta = {(etiquetas == 'alta').sum()}, baja = {(etiquetas == 'baja').sum()}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    (visitas_cat > 250) and (valoraciones_cat < 3.0) da un ValueError porque el operador and de Python solo sirve para un único True o False, no para un array entero de booleanos. Para combinar máscaras elemento a elemento en NumPy hay que usar & y mantener los paréntesis en cada condición.

    Si filtraras X pero no y, ambos dejarían de tener el mismo número de filas y se perdería la correspondencia entre cada producto y sus unidades vendidas.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Bloque 3 · Estadística y datos incompletos

    ## Ejercicio 7 · Estadísticas por eje, orden y percentiles

    *Nivel: medio · Capítulo 1.4 · sección 9*

    La matriz `ventas_semana` recoge las ventas diarias (en €) de cinco categorías
    de TechShop durante una semana: **una fila por categoría** y **una columna por
    día** (de lunes a domingo).

    **Se pide:**

    1. Calcula el total y la media de **toda** la matriz; la media **por
       categoría** (una por fila) y la media **por día** (una por columna).
       Muestra cada resultado con su `shape` y redondea las medias a 1 decimal.
    2. Con `argmax` y `argmin`, muestra el **nombre de la categoría** con más
       ventas totales y el **nombre del día** con menos ventas totales.
    3. Muestra un **ranking** de las categorías de mayor a menor ventas totales,
       con su total (usa `argsort`).
    4. Calcula con `np.percentile` el primer cuartil (25), el tercer cuartil (75) y
       el rango intercuartílico (`IQR = Q3 − Q1`) de **todos los valores** de la
       matriz. Un valor es *atípico* si queda fuera del intervalo
       `[Q1 − 1.5 · IQR, Q3 + 1.5 · IQR]`. Muestra **ambos umbrales** y, con
       `np.where(máscara)`, la categoría y el día de cada valor atípico (combina
       las dos condiciones con `|`).
    5. Calcula con `np.corrcoef` la correlación entre las ventas diarias de
       *Audio* y de *Periféricos* (con 2 decimales), y el acumulado semanal
       (`np.cumsum`) de *Portátiles*.

    En «Tu respuesta»: ¿qué forma tiene el resultado de `axis=0` y el de
    `axis=1`, y cuál de las dos «hace desaparecer» las columnas? Mira los valores
    atípicos del apartado 4: ¿es razonable llamarlos así? ¿Qué cambiarías en el
    cálculo? ¿Tiene sentido el umbral inferior con ventas? Y, sobre la correlación del apartado 5: ¿significa que vender audio
    **hace** vender periféricos?
    """)
    return


@app.cell
def _(np):
    # Datos del ejercicio (no los modifiques)
    categorias = np.array(["Audio", "Periféricos", "Monitores", "Portátiles", "Accesorios"])
    dias = np.array(["lun", "mar", "mié", "jue", "vie", "sáb", "dom"])
    ventas_semana = np.array([
        [ 820,  760,  910,  880, 1450, 1620, 1100],   # Audio
        [ 640,  700,  655,  690,  980, 1210,  890],   # Periféricos
        [1900, 2100, 1850, 2000, 2300, 3900, 1500],   # Monitores
        [4200, 3900, 4500, 4100, 5200, 5600, 2800],   # Portátiles
        [ 310,  295,  330,  305,  520,  610,  480],   # Accesorios
    ])

    # 1. Resúmenes globales y por eje
    total_matriz = ventas_semana.sum()
    media_matriz = ventas_semana.mean()
    media_categoria = ventas_semana.mean(axis=1)
    media_dia = ventas_semana.mean(axis=0)

    print(f"Total matriz -> {total_matriz}, {total_matriz.shape}")
    print(f"Media matriz -> {media_matriz:.1f}, {media_matriz.shape}")
    print(f"Media por categoría -> {np.round(media_categoria, 1)}, {media_categoria.shape}")
    print(f"Media por día -> {np.round(media_dia, 1)}, {media_dia.shape}")

    # 2. Categoría con más ventas y día con menos
    print(f"Categoría con más ventas -> {categorias[np.argmax(ventas_semana.sum(axis=1))]}")
    print(f"Día con menos ventas -> {dias[np.argmin(ventas_semana.sum(axis=0))]}")

    # 3. Ranking de categorías
    ranking = np.argsort(ventas_semana.sum(axis=1))[::-1]

    for posicion, (venta, categoria) in enumerate(zip(ventas_semana[ranking], categorias[ranking])):
        print(f"{posicion + 1}. {categoria} -> {venta.sum()}")

    # 4. Cuartiles y valores atípicos
    q1 = np.percentile(ventas_semana, 25)
    q3 = np.percentile(ventas_semana, 75)
    iqr = q3 - q1

    umbral_inf = q1 - 1.5 * iqr
    umbral_sup = q3 + 1.5 * iqr

    print(f"Q1 = {q1:.2f} | Q3 = {q3:.2f} | IQR = {iqr:.2f}")
    print(f"Umbral inferior = {umbral_inf:.2f} € | Umbral superior = {umbral_sup:.2f} €")

    mascara = (ventas_semana < umbral_inf) | (ventas_semana > umbral_sup)
    filas_atipicas, cols_atipicas = np.where(mascara)

    print("Valores atípicos detectados:")
    for f, c in zip(filas_atipicas, cols_atipicas):
        print(f"- {categorias[f]} ({dias[c]}): {ventas_semana[f, c]} €")

    # 5. Correlación y acumulado
    corr_audio_perif = np.corrcoef(ventas_semana[0], ventas_semana[1])[0, 1]
    acumulado_portatiles = np.cumsum(ventas_semana[3])

    print(f"Correlación Audio vs Periféricos -> {corr_audio_perif:.2f}")
    print("Acumulado semanal de Portátiles:")
    for dia, acum in zip(dias, acumulado_portatiles):
        print(f"{dia}: {acum} €")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    El resultado de axis=0 tiene forma (7,) y el de axis=1 tiene forma (5,), por lo que la operación que «hace desaparecer» las columnas es axis=1.

    Respecto a los valores atípicos del apartado 4, no es razonable llamarlos así porque detecta como atípicos tres días de Portátiles que en realidad son cifras normales para esa categoría por su alto precio, para mejorarlo, calcularía los cuartiles y el IQR por separado para cada categoría (axis=1) en lugar de mezclar todas las ventas juntas, ya que tienen escalas muy distintas y así también se detectarían picos realmente raros como el sábado de Monitores.

    El umbral inferior no tiene sentido con ventas porque sale negativo y las ventas no pueden ser menores que cero.

    Por último, que la correlación entre Audio y Periféricos sea muy alta no significa que vender audio haga vender periféricos, porque correlación no implica causalidad; simplemente ambas categorías suben y bajan a la vez por un factor externo común, como que la tienda recibe más clientes los viernes y sábados.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 8 · Valores faltantes, copias y vistas

    *Nivel: medio-alto · Capítulo 1.4 · secciones 10 y 13*

    En datos reales faltan valores. En NumPy un decimal faltante es `np.nan`, y
    tiene dos propiedades molestas: **contagia** a las operaciones y **no se
    puede buscar con `==`**. Además, algunas operaciones de NumPy devuelven una
    **vista** (comparte memoria con el original) y no una copia, así que
    modificarla altera los datos de partida. Aquí tienes `X_nan` (visitas y
    valoración) e `y_nan`; a dos productos les falta la valoración.

    **Se pide:**

    1. Muestra la media de `valoraciones_nan` con `mean()` y con `np.nanmean`;
       cuántos `NaN` hay (con `np.isnan`) y el resultado de
       `(valoraciones_nan == np.nan).sum()`.
    2. **Opción A, eliminar.** Crea `X_sin_nan` e `y_sin_nan` quitando las
       observaciones con valoración faltante, **manteniéndolas alineadas**.
       Muestra sus `shape` y comprueba con `assert` que no queda ningún `NaN` y
       que `X_sin_nan` e `y_sin_nan` tienen el mismo número de filas.
    3. **Opción B, imputar.** En una **copia** de `X_nan`, sustituye los `NaN` de
       la valoración por la **mediana** (`np.nanmedian`) de esa columna. Muestra
       la mediana usada, cuántos `NaN` quedan en la copia y cuántos en el
       original.
    4. La función `imputar_con_media` la ha escrito un compañero. Llámala con una
       **copia** de `valoraciones_nan` y comprueba cuántos `NaN` tiene esa copia
       **después** de la llamada. Escribe después `imputar_con_media_segura`, que
       haga lo mismo pero **no modifique** el array que recibe, y demuestra con
       una copia que el argumento conserva sus `NaN` y que el resultado no
       comparte memoria con él (`np.shares_memory`).
    5. Sobre una copia de trabajo de `valoraciones_nan`, crea `vista_cinco =
       copia[:5]` y `seleccion = copia[copia > 4]`. Muestra si cada una tiene
       como `.base` la copia (`.base is copia`). Después pon `vista_cinco[0] =
       0.0` y muestra `copia[0]`.

    En «Tu respuesta»: ¿eliminar o imputar? Justifica tu decisión para este caso
    (2 de 10 observaciones) y di qué riesgo tiene cada opción. Explica por qué la
    función del compañero es peligrosa.
    """)
    return


@app.cell
def _(np):
    # Datos del ejercicio (no los modifiques)
    visitas_nan = np.array([120, 250, 80, 300, 170, 210, 95, 140, 60, 330])
    valoraciones_nan = np.array([4.2, np.nan, 3.1, 4.8, 2.5, np.nan, 3.9, 4.4, 3.6, 4.9])
    unidades_nan = np.array([90, 150, 40, 210, 100, 130, 55, 85, 30, 220])
    X_nan = np.column_stack([visitas_nan, valoraciones_nan])
    y_nan = unidades_nan


    def imputar_con_media(columna):
        """Versión del compañero: rellena los NaN con la media de la columna."""
        columna[np.isnan(columna)] = np.nanmean(columna)
        return columna


    # 1. El contagio de NaN
    print(f"Media con mean() -> {valoraciones_nan.mean()}")
    print(f"Media con np.nanmean -> {np.nanmean(valoraciones_nan):.3f}")
    print(f"Cantidad de NaN (np.isnan) -> {np.isnan(valoraciones_nan).sum()}")
    print(f"Comparación con == np.nan -> {(valoraciones_nan == np.nan).sum()}")

    # 2. Opción A: eliminar, manteniendo X e y alineadas
    mascara_validas = ~np.isnan(X_nan[:, 1])
    X_sin_nan = X_nan[mascara_validas]
    y_sin_nan = y_nan[mascara_validas]

    print(f"shape X_sin_nan -> {X_sin_nan.shape}")
    print(f"shape y_sin_nan -> {y_sin_nan.shape}")

    assert not np.isnan(X_sin_nan).any(), "X_sin_nan contiene valores NaN"
    assert not np.isnan(y_sin_nan).any(), "y_sin_nan contiene valores NaN"
    assert X_sin_nan.shape[0] == y_sin_nan.shape[0], "X e y tienen distinto número de filas"

    # 3. Opción B: imputar la mediana en una copia
    copia_X_nan = X_nan.copy()
    mediana_val = np.nanmedian(copia_X_nan[:, 1]) 
    mascara_nan_val = np.isnan(copia_X_nan[:, 1])
    copia_X_nan[mascara_nan_val, 1] = mediana_val

    print(f"Mediana usada -> {mediana_val}")
    print(f"NaN restantes en copia -> {np.isnan(copia_X_nan).sum()}")
    print(f"NaN en original -> {np.isnan(X_nan).sum()}")

    # 4. La función del compañero y la versión segura
    copia_comp = valoraciones_nan.copy()
    res_comp = imputar_con_media(copia_comp)
    print(f"NaN en copia_comp después de imputar_con_media -> {np.isnan(copia_comp).sum()}")


    def imputar_con_media_segura(columna):
        """Devuelve una copia con los NaN rellenados con la media, sin alterar el original."""
        resultado = columna.copy()
        resultado[np.isnan(resultado)] = np.nanmean(resultado)
        return resultado


    copia_seg = valoraciones_nan.copy()
    res_seg = imputar_con_media_segura(copia_seg)
    print(f"NaN en copia_seg después de versión segura -> {np.isnan(copia_seg).sum()}")
    print(f"NaN en resultado -> {np.isnan(res_seg).sum()}")
    print(f"Comparten memoria -> {np.shares_memory(copia_seg, res_seg)}")

    # 5. Vista o copia
    copia = valoraciones_nan.copy()
    vista_cinco = copia[:5]
    seleccion = copia[copia > 4]

    print(f"vista_cinco.base es copia -> {vista_cinco.base is copia}")
    print(f"seleccion.base es copia -> {seleccion.base is copia}")

    vista_cinco[0] = 0.0
    print(f"copia[0] después de modificar vista_cinco[0] -> {copia[0]}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    En este caso conviene imputar los valores faltantes usando la mediana, ya que al tener solo 10 observaciones, eliminar 2 filas supone perder el 20 % de todo el conjunto y desperdiciar información válida. Ambas opciones tienen riesgos, eliminar reduce demasiado el tamaño de la muestra y puede sesgar el análisis si los datos no faltan por casualidad, mientras que imputar introduce valores artificiales que reducen la variabilidad real de la columna y pueden distorsionar la relación entre las valoraciones y las ventas si esos dos productos tenían en realidad puntuaciones muy alejadas de la mediana.

    La función del compañero es peligrosa porque modifica directamente el array original en memoria en lugar de trabajar sobre una copia, aunque su return dé impresión de estar devolviendo un array nuevo.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Bloque 4 · Hacia el modelo

    ## Ejercicio 9 · *Broadcasting*: estandarizar y buscar el producto más parecido

    *Nivel: alto · Capítulo 1.4 · sección 11*

    El *broadcasting* permite operar arrays de formas distintas «estirando» el
    pequeño. Con él se estandariza `X` (una operación que verás en casi todos los
    modelos) y se calculan distancias entre observaciones. Es la base de una idea
    muy simple de ML: **para predecir un producto nuevo, mira cuál se le parece
    más**.

    **Se pide:**

    1. Calcula las medias y las desviaciones típicas **por columna** de `X_prod`
       (`axis=0`) y estandarízala con `(X_prod - medias) / desvios`. Muestra la
       `shape` de las medias, de los desvíos y del resultado, y comprueba con
       `np.allclose` que cada columna estandarizada tiene media 0 y desviación 1.
    2. `ventas_canal` guarda las ventas de cinco productos en tres canales (web,
       tienda y app). Calcula la **distribución porcentual por producto** (cada
       fila debe sumar 100) dividiendo cada fila entre su total con
       `keepdims=True`. Comprueba con `np.allclose` que todas las filas suman
       100. Después, **sin** `keepdims` y dentro de un `try … except
       ValueError`, intenta la misma división e imprime el mensaje del error.
    3. Ha llegado un producto nuevo, `nuevo` (visitas, valoración, precio).
       Calcula su **distancia euclídea** a los 12 productos de `X_prod` con
       broadcasting (`sqrt(suma de (X − nuevo)²)` por filas) y muestra el índice y
       la distancia de los **tres más parecidos**.
    4. Repite el apartado 3 **estandarizando también `nuevo`** con las medias y
       desvíos de `X_prod` (no con los suyos propios, que no tiene). Muestra de
       nuevo los tres más parecidos. Compara el más cercano en cada caso
       mostrando su fila de `X_prod`.

    En «Tu respuesta»: explica qué `shape` tienen los dos operandos de
    `(X_prod - medias)` y qué hace NumPy para restarlos; por qué falla el
    apartado 2 sin `keepdims`; y por qué el producto más parecido **cambia** al
    estandarizar y cuál de los dos resultados es más razonable.
    """)
    return


@app.cell
def _(np):
    # Datos del ejercicio (no los modifiques)
    _rng = np.random.default_rng(5)
    _visitas = _rng.integers(50, 500, size=12)
    _valoraciones = np.round(_rng.uniform(1, 5, size=12), 1)
    _precios = np.round(_rng.uniform(15, 350, size=12), 2)
    X_prod = np.column_stack([_visitas, _valoraciones, _precios])   # (12, 3)
    ventas_canal = np.array([
        [120, 300, 80],     # web, tienda, app
        [450, 150, 400],
        [ 60,  90, 30],
        [200, 600, 100],
        [310, 205, 485],
    ])
    nuevo = np.array([175, 4.7, 307.00])   # visitas, valoración, precio

    # 1. Estandarizar por columnas
    medias = X_prod.mean(axis=0)
    desvios = X_prod.std(axis=0)
    X_est = (X_prod - medias) / desvios

    print(f"shape medias -> {medias.shape}")
    print(f"shape desvios -> {desvios.shape}")
    print(f"shape X_est -> {X_est.shape}")

    print("¿media 0 en cada columna?", np.allclose(X_est.mean(axis=0), 0))
    print("desviación 1 en cada columna?", np.allclose(X_est.std(axis=0), 1))

    # 2. Porcentajes por fila con keepdims
    totales = ventas_canal.sum(axis=1, keepdims=True)
    porcentajes = (ventas_canal / totales) * 100

    print("Distribución porcentual por producto:\n", np.round(porcentajes, 2))
    print("¿Todas las filas suman 100?", np.allclose(porcentajes.sum(axis=1), 100))

    try:
        totales_sin = ventas_canal.sum(axis=1)
        porcentajes_error = (ventas_canal / totales_sin) * 100
    except ValueError as e:
        print(f"Error sin keepdims -> {e}")

    # 3. Producto más parecido con las unidades originales
    distancia_euclidea = np.sqrt(np.sum((X_prod - nuevo) ** 2, axis=1))
    top_3 =  np.argsort(distancia_euclidea)[:3]

    print(f"3 más parecidos:")
    for index in top_3:
        print(f"Índice {index} | Distancia: {distancia_euclidea[index]:.2f}")

    # 4. Producto más parecido estandarizando
    nuevo_estandarizado = (nuevo - medias) / desvios
    distancia_estandarizada = np.sqrt(np.sum((X_est - nuevo_estandarizado) ** 2, axis=1))
    top_3_estandarizado = np.argsort(distancia_estandarizada)[:3]

    print("3 más parecidos:")
    for index in top_3_estandarizado:
        print(f"Índice {index} | Distancia: {distancia_estandarizada[index]:.2f}")

    mejor_orig = top_3[0]
    mejor_est = top_3_estandarizado[0]
    print(f"Producto nuevo -> {nuevo}")
    print(f"Más cercano (original) -> índice {mejor_orig}: {X_prod[mejor_orig]}")
    print(f"Más cercano (estandar) -> índice {mejor_est}: {X_prod[mejor_est]}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    En la resta, la tabla X_prod tiene 12 filas y 3 columnas y medias es solo una lista con 3 números. Como ambos coinciden en tener 3 columnas, NumPy repite esa fila de 3 medias 12 veces hacia abajo para poder restarle a cada columna su propia media.

    En el apartado 2 falla sin keepdims porque los totales de cada producto quedan como una lista suelta de 5 números en vez de una columna de 5 filas, al intentar dividir la tabla de 5 por 3 entre esa lista, NumPy intenta emparejar los 5 totales con las 3 columnas y da error porque no coinciden.

    El producto más parecido cambia al estandarizar porque los datos originales usan números de tamaños muy distintos, las visitas y los precios llegan a los cientos, mientras que la valoración solo va del 1 al 5. El resultado estandarizado es más razonable, ya que pone las tres características en igualdad de condiciones y encuentra un producto que se parece de verdad en todo y no solo en los números más grandes.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 10 · Simular, repartir y predecir con `X @ w`

    *Nivel: integrador · Capítulo 1.4 · secciones 12 a 14*

    Para terminar, un mini-proyecto con todo lo anterior. Simularás ventas de
    TechShop con una semilla fija, separarás las observaciones en dos grupos y
    medirás si un modelo lineal hecho a mano **mejora** una referencia muy simple:
    predecir siempre la media.

    **Se pide:**

    1. Con `np.random.default_rng(semilla)` simula `n_productos` (200) productos: `visitas` (enteros de
       50 a 499), `valoracion` (uniforme de 1 a 5, con un decimal) y `unidades`
       = `0.3 · visitas + 15 · valoracion + ruido`, donde el ruido es normal de
       media 0 y desviación 12; redondea las unidades a enteros. Construye `X`
       `(200, 2)` e `y` `(200,)`, comprueba sus formas con `assert` y muestra
       las tres primeras filas de `X` y los tres primeros valores de `y`.
    2. Comprueba la **reproducibilidad**: crea un segundo generador con la misma
       semilla, repite la simulación de `visitas` y comprueba con
       `np.array_equal` que obtienes exactamente lo mismo.
    3. **Reparte** con `rng.permutation`: 160 observaciones para entrenar y 40 para
       evaluar. Crea `X_ent`, `X_prueba`, `y_ent`, `y_prueba`, muestra sus
       `shape` y comprueba con `np.isin` que ningún índice está en los dos
       grupos.
    4. Predice con `X_prueba @ w + b` usando `w = [0.25, 12.0]` y `b = 0.0`.
       Muestra la `shape` de la predicción, el **error medio absoluto** (MAE) del
       modelo y el MAE de la **referencia** (predecir siempre la media de
       `y_ent`), ambos en el grupo de prueba y con 2 decimales. Indica cuánto
       mejora (en %).
    5. **Ajusta los pesos a mano**: prueba al menos tres combinaciones de `w` y
       `b` más y quédate con la mejor (menor MAE en **entrenamiento**, no en
       prueba). Muestra una tabla sencilla con las combinaciones probadas y,
       para la elegida, su MAE en prueba.
    6. Muestra las `shape` de `X_ent.T`, de `X_ent.T @ X_ent` y de `X_ent * w`.
       ¿Qué diferencia hay entre `X_ent * w` y `X_ent @ w`?
    7. *Ampliación (opcional).* Ajusta los pesos «de verdad» con
       `np.linalg.lstsq`: añade una columna de unos a `X_ent` (para el sesgo) y
       compara el MAE en prueba con el de tu mejor combinación.

    En «Tu respuesta»: ¿por qué se evalúa en el grupo de prueba y no en el de
    entrenamiento? ¿Mejora tu modelo la referencia? Escribe también una frase
    sobre el límite de trabajar con datos simulados.
    """)
    return


@app.cell
def _(np):
    # Datos del ejercicio (no los modifiques)
    semilla = 2026
    n_productos = 200

    # 1. Simulación reproducible
    rng = np.random.default_rng(semilla)

    visitas_simulacion = rng.integers(50, 500, size=n_productos)
    valoraciones_simulacion = np.round(rng.uniform(1, 5, size=n_productos), 1)
    ruido = rng.normal(0, 12, size=n_productos)
    unidades_simulacion = np.round(0.3 * visitas_simulacion + 15 * valoraciones_simulacion + ruido).astype(int)

    X_simulacion = np.column_stack([visitas_simulacion, valoraciones_simulacion])
    y_simulacion = unidades_simulacion

    assert X_simulacion.shape == (n_productos, 2), f"Shape inesperada de X: {X_simulacion.shape}"
    assert y_simulacion.shape == (n_productos,), f"Shape inesperada de y: {y_simulacion.shape}"

    print("Primeras 3 filas de X:\n", X_simulacion[:3])
    print("Primeros 3 valores de y:", y_simulacion[:3])

    # 2. Reproducibilidad
    rng_copia = np.random.default_rng(semilla)
    visitas_simulacion_copia = rng_copia.integers(50, 500, size=n_productos)
    print(f"Visitas idénticas con la misma semilla -> {np.array_equal(visitas_simulacion, visitas_simulacion_copia)}")

    # 3. Reparto entrenamiento / prueba
    indices = rng.permutation(n_productos)
    idx_ent = indices[:160]
    idx_prueba = indices[160:]

    X_ent, X_prueba = X_simulacion[idx_ent], X_simulacion[idx_prueba]
    y_ent, y_prueba = y_simulacion[idx_ent], y_simulacion[idx_prueba]

    print(f"Shapes -> X_ent: {X_ent.shape}, X_prueba: {X_prueba.shape}, y_ent: {y_ent.shape}, y_prueba: {y_prueba.shape}")
    print(f"Ningún índice repetido entre ambos grupos -> {not np.isin(idx_ent, idx_prueba).any()}")

    # 4. Predicción y comparación con la referencia
    w = np.array([0.25, 12.0])
    b = 0.0

    y_pred = X_prueba @ w + b
    mae_modelo = np.mean(np.abs(y_prueba - y_pred))

    media_ent = y_ent.mean()
    mae_ref = np.mean(np.abs(y_prueba - media_ent))
    mejora_pct = (1 - mae_modelo / mae_ref) * 100

    print(f"shape -> {y_pred.shape}")
    print(f"MAE modelo -> {mae_modelo:.2f}")
    print(f"MAE referencia -> {mae_ref:.2f}")
    print(f"Mejora sobre referencia -> {mejora_pct:.2f}%")

    # 5. Ajuste a mano (se elige con el entrenamiento)
    combinaciones = [
        (np.array([0.25, 12.0]), 0.0),
        (np.array([0.28, 14.0]), 2.0),
        (np.array([0.30, 15.0]), 0.0),
        (np.array([0.32, 16.0]), -3.0),
    ]

    mejor_mae_ent = np.inf
    mejor_w, mejor_b = None, None

    print("Combinaciones probadas:")
    print(f"{'w':<16} | {'b':>5} | {'MAE ent.':>8}")
    print("-" * 36)
    for w_cand, b_cand in combinaciones:
        pred_ent = X_ent @ w_cand + b_cand
        mae_ent = np.mean(np.abs(y_ent - pred_ent))
        print(f"{str(w_cand):<16} | {b_cand:>5.1f} | {mae_ent:>8.2f}")
        if mae_ent < mejor_mae_ent:
            mejor_mae_ent = mae_ent
            mejor_w, mejor_b = w_cand, b_cand

    mae_prueba_mejor = np.mean(np.abs(y_prueba - (X_prueba @ mejor_w + mejor_b)))
    print(f"Elegida: w={mejor_w}, b={mejor_b} -> MAE en prueba: {mae_prueba_mejor:.2f}")

    # 6. Formas y diferencia entre * y @
    print(f"Shape X_ent.T         -> {X_ent.T.shape}")
    print(f"Shape X_ent.T @ X_ent -> {(X_ent.T @ X_ent).shape}")
    print(f"Shape X_ent * w       -> {(X_ent * w).shape}")

    # Diferencias
    # X_ent * w multiplica cada columna por su peso y mantiene la tabla.
    # X_ent @ w multiplica cada columna por su peso y suma ambos resultados en cada fila, devolviendo una única predicción por producto.

    # 7. Ampliación (opcional): mínimos cuadrados
    X_ent_unos = np.column_stack([X_ent, np.ones(len(X_ent))])
    params, _, _, _ = np.linalg.lstsq(X_ent_unos, y_ent, rcond=None)
    w_lstsq, b_lstsq = params[:2], params[2]

    mae_prueba_lstsq = np.mean(np.abs(y_prueba - (X_prueba @ w_lstsq + b_lstsq)))
    print(f"Ajuste lstsq -> w: {np.round(w_lstsq, 4)}, b: {b_lstsq:.4f}")
    print(f"MAE prueba (lstsq) -> {mae_prueba_lstsq:.2f}")
    print(f"MAE prueba (mejor a mano) -> {mae_prueba_mejor:.2f}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    Se evalúa con el grupo de prueba y no con el de entrenamiento porque esos productos son casos nuevos que no hemos usado para ajustar nuestros cálculos, si nos fijáramos solo en el grupo de entrenamiento nos estaríamos engañando, ya que hemos elegido los números precisamente para acertar ahí y no sabríamos si funcionará bien con productos que lleguen en el futuro.

    El modelo sí mejora la referencia básica, porque tener en cuenta las visitas y la nota de cada producto permite acercarse mucho más a las ventas reales que predecir siempre el mismo promedio para todos.

    Por último, el principal límite de trabajar con datos simulados es que son perfectos, ya que siguen exactamente una regla que hemos inventado nosotros, mientras que en una tienda de verdad siempre influyen factores imprevisibles como ofertas, modas o la competencia.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Antes de entregar

    - [ ] He rellenado `alumno` al principio.
    - [ ] No queda ninguna celda con error.
    - [ ] He escrito la respuesta en todas las celdas «Tu respuesta».
    - [ ] He usado operaciones vectorizadas, sin bucles sobre los elementos.
    - [ ] He comprobado las `shape` de `X` e `y` y he usado la misma máscara en ambas.
    - [ ] No he modificado los datos de partida (he trabajado con `.copy()`).
    - [ ] Mi código tiene comentarios donde la lógica no es evidente.
    """)
    return


if __name__ == "__main__":
    app.run()
