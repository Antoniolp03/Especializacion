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
    # Boletín 2 · Pandas: tablas, selección, resúmenes y unión

    **Machine Learning · Unidad 1 · Capítulo 1.5**

    Este boletín tiene **10 ejercicios** y sigue el orden del capítulo, con el caso
    conductor de TechShop:

    | Bloque | Ejercicios | Tema |
    |---|---|---|
    | 1 · Series, tablas y carga | 1 a 3 | `Series`, `DataFrame`, `read_csv`, inspección, `loc` e `iloc` |
    | 2 · Filtrar y transformar | 4 a 6 | condiciones, orden, columnas nuevas, texto y fechas |
    | 3 · Faltantes y resúmenes | 7 y 8 | `NaN`, imputar o eliminar, `groupby`, `pivot_table` |
    | 4 · Combinar y preparar | 9 y 10 | `merge`, cardinalidad, `X` e `y` |

    La dificultad **sube poco a poco**: los ejercicios 1 a 3 son básicos y el 10
    repasa lo anterior.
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

    Cada ejercicio tiene tres partes:

    1. Una celda con el **enunciado**.
    2. Una celda de **código**, con los datos ya escritos. Escribe tu código
       debajo de cada apartado.
    3. Una celda **«Tu respuesta»**: haz **doble clic** para editarla y escribe tu
       explicación.

    **Reglas de marimo.**

    - **Un nombre solo puede crearse en una celda** (variables, funciones e
      importaciones). Si dos celdas crean el mismo nombre, marimo da error. Usa
      nombres distintos en cada ejercicio, o empieza el nombre por `_`
      (`_fila`) para que sea privado de esa celda.
    - **No modifiques** la tabla `pedidos`. Si necesitas cambiarla, trabaja con
      una copia: `.copy()`.
    - Muestra los resultados con `print()`.
    - Usa operaciones de Pandas, **sin bucles** sobre las filas.
    - La **primera celda** (`import marimo as mo`) es necesaria: no la borres.
    - Antes de entregar, comprueba que **no queda ninguna celda con error**.

    **Qué se valora.** Cada ejercicio puntúa sobre 1 punto: resultado correcto,
    código **comentado y legible**, y una **justificación** breve en «Tu
    respuesta».

    **Un hábito útil.** Antes de ejecutar, **predice la `shape`** del resultado.

    **Entrega.** Guarda el archivo y súbelo a la tarea de Moodle. Los apartados
    marcados *Ampliación (opcional)* no son obligatorios.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Importaciones y datos

    Esta celda crea la tabla `pedidos` que usarán varios ejercicios: 16 pedidos
    de TechShop. **No la modifiques.** Fíjate en que `edad_cliente` tiene
    valores que faltan y en que `fecha_pedido` es texto.

    | Columna | Significado |
    |---|---|
    | `id_pedido`, `fecha_pedido` | identificador y fecha del pedido |
    | `producto`, `ciudad`, `canal` | qué se compró, dónde y por qué canal |
    | `cantidad`, `precio_unitario` | unidades y precio de cada una (€) |
    | `edad_cliente` | edad del cliente (puede faltar) |
    | `devuelto` | 1 si el pedido se devolvió, 0 si no |
    """)
    return


@app.cell
def _():
    import io

    import pandas as pd

    pedidos = pd.DataFrame(
        {
            "id_pedido": [f"P-{n:03d}" for n in range(1, 17)],
            "fecha_pedido": [
                "2026-01-05", "2026-01-12", "2026-01-20", "2026-02-02",
                "2026-02-09", "2026-02-17", "2026-02-25", "2026-03-03",
                "2026-03-11", "2026-03-18", "2026-03-26", "2026-04-04",
                "2026-04-14", "2026-04-22", "2026-04-30", "2026-05-06",
            ],
            "producto": [
                "Teclado", "Monitor", "Ratón", "Webcam",
                "Auriculares", "Teclado", "Monitor", "Hub USB",
                "Ratón", "Auriculares", "Monitor", "Webcam",
                "Teclado", "Hub USB", "Auriculares", "Ratón",
            ],
            "ciudad": [
                "Madrid", "Sevilla", "Madrid", "Valencia",
                "Madrid", "Sevilla", "Madrid", "Valencia",
                "Sevilla", "Valencia", "Valencia", "Madrid",
                "Madrid", "Sevilla", "Sevilla", "Valencia",
            ],
            "canal": [
                "online", "tienda", "online", "online",
                "tienda", "online", "online", "tienda",
                "tienda", "online", "tienda", "online",
                "tienda", "online", "online", "online",
            ],
            "cantidad": [1, 1, 3, 2, 1, 2, 2, 4, 2, 1, 1, 1, 3, 2, 2, 5],
            "precio_unitario": [
                45.0, 180.0, 20.0, 60.0, 75.0, 45.0, 180.0, 15.0,
                20.0, 75.0, 170.0, 60.0, 45.0, 15.0, 75.0, 20.0,
            ],
            "edad_cliente": [
                34, 52, None, 28, 41, None, 37, 23,
                45, 31, None, 29, 48, 26, 39, 33,
            ],
            "devuelto": [0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0],
        }
    )
    return io, pd, pedidos


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Bloque 1 · Series, tablas y carga

    ## Ejercicio 1 · Series y DataFrames

    *Nivel: básico · Capítulo 1.5 · secciones 1 y 2*

    Una **Series** es una columna con etiquetas; un **DataFrame** es una tabla.

    **Se pide:**

    1. Crea una Series `precios` con `precios_lista` y los nombres como índice.
       Muéstrala, con su `dtype` y su `shape`.
    2. Muestra el precio del monitor **por etiqueta** y el del tercer producto
       **por posición**.
    3. Muestra los precios con un 21 % de IVA (sin cambiar `precios`).
    4. Crea un DataFrame `catalogo` con las tres listas (`producto`,
       `categoria`, `precio`). Muestra su `shape` y sus `dtypes`.
    5. Pasa la columna `precio` a NumPy y muestra el tipo y la `shape` del
       resultado.

    En «Tu respuesta»: diferencias entre una Series y un array de NumPy, y entre
    `precios["Monitor"]` y `precios.iloc[1]`.
    """)
    return


@app.cell
def _(pd):
    # Datos del ejercicio (no los modifiques)
    nombres_productos = ["Teclado", "Monitor", "Webcam", "Ratón"]
    precios_lista = [45.0, 180.0, 60.0, 20.0]
    categorias_lista = ["Periféricos", "Pantallas", "Periféricos", "Periféricos"]

    # 1. La Series de precios
    _precios = pd.Series(precios_lista, index = nombres_productos)

    print(_precios)
    print(f"dtype -> {_precios.dtype}")
    print(f"shape -> {_precios.shape}")

    # 2. Por etiqueta y por posición
    print(f"Precio monitor -> {_precios["Monitor"]}")
    print(f"Precio tercer producto -> {_precios.iloc[2]}")

    # 3. Precios con IVA
    print(f"Precios con IVA -> {_precios * 1.21}")

    # 4. El DataFrame
    _catalogo = pd.DataFrame({
        "producto": nombres_productos,
        "categoria": categorias_lista,
        "precio": precios_lista
    })

    print(f"shape Dataframe -> {_catalogo.shape}")
    print(f"dtypes Dataframe -> {_catalogo.dtypes}")

    # 5. De Pandas a NumPy
    _precio_numpy = _catalogo["precio"].to_numpy()

    print(f"tipo precio numpy -> {_precio_numpy.dtype}")
    print(f"shape precio numpy -> {_precio_numpy.shape}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    Una Series de Pandas está construida sobre un array de NumPy, pero mientras un ndarray puede tener varias dimensiones y solo utiliza índices posicionales, una Series es siempre unidimensional y añade un índice explícito y personalizable con etiquetas.

    La diferencia entre precios["Monitor"] y precios.iloc[1] es que para poder llamar a un valor por su índice en formato texto, necesitas crear la Series con un índice personalizado, el índice por defecto es número y únicamente se podría acceder con .iloc[ ].
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 2 · Cargar e inspeccionar un CSV

    *Nivel: básico · Capítulo 1.5 · sección 3*

    Antes de usar una tabla hay que **mirarla**. `texto_resenas` contiene un
    CSV de reseñas, escrito dentro del propio cuaderno. Se lee con
    `pd.read_csv(io.StringIO(texto_resenas))`, igual que si fuera un archivo.

    **Se pide:**

    1. Lee las reseñas en un DataFrame `resenas`. Muestra su `shape` y las
       primeras 3 filas.
    2. Muestra `dtypes` e `info()`.
    3. Cuenta los **faltantes por columna** y las **filas duplicadas**.
    4. Muestra `describe()` de `puntuacion` y los `value_counts()` de
       `producto`.

    En «Tu respuesta»: ¿qué columnas tienen faltantes? ¿Por qué `puntuacion` es
    `float64` si solo hay números enteros? ¿Qué harías con la fila duplicada?
    """)
    return


@app.cell
def _(io, pd):
    # Datos del ejercicio (no los modifiques)
    texto_resenas = "\n".join(
        [
            "id_resena,producto,puntuacion,comentario",
            "R-01,Teclado,5,Muy cómodo",
            "R-02,Monitor,4,Buena imagen",
            "R-03,Webcam,,",
            "R-04,Ratón,3,Algo pequeño",
            "R-05,Teclado,4,",
            "R-06,Monitor,5,Perfecto",
            "R-07,Ratón,3,Algo pequeño",
            "R-04,Ratón,3,Algo pequeño",
        ]
    )

    # En esta celda no se muestran todos los resultados a la vez porque marimo trunca la salida por ser muy larga

    # 1. Leer y mirar
    _resenas = pd.DataFrame(pd.read_csv(io.StringIO(texto_resenas)))

    print(f"shape resenas -> {_resenas.shape}")
    print(f"Primeras 3 filas: \n{_resenas.head(3)}")

    # 2. Tipos
    print(f"dtypes resenas: \n{_resenas.dtypes}")
    print(f"info() resenas -> {_resenas.info()}")

    # 3. Faltantes y duplicados
    _faltantes_por_columna = _resenas.isna().sum()
    print(f"Faltantes por columna: \n{_faltantes_por_columna[_faltantes_por_columna > 0]}")

    print(f"Filas duplicadas: \n{_resenas.duplicated().sum()}")

    # 4. Resúmenes
    print(f"describe() puntuacion: \n{_resenas["puntuacion"].describe()}")
    print(f"value_counts() producto: \n{_resenas["producto"].value_counts()}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    Las columnas que tienen faltantes son puntuacion y comentario. Puntuacion tiene tipo float64 porque tiene valores faltantes. Para el caso de los duplicados, si queremos que desaparezcan, deberíamos de utilizar keep="first".
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 3 · Seleccionar columnas y filas

    *Nivel: básico · Capítulo 1.5 · secciones 4.1 y 4.3*

    Trabaja con `tabla_ej3`, una copia de `pedidos`.

    **Se pide:**

    1. Selecciona la columna `producto` (una Series) y las columnas `producto`,
       `cantidad` y `precio_unitario` (un DataFrame). Muestra el tipo y la
       `shape` de cada una.
    2. Con `loc`, selecciona las filas con etiqueta **0 a 2** y las columnas
       `id_pedido` y `ciudad`. Muestra el resultado y su `shape`.
    3. Con `iloc`, selecciona las filas de posición **0 a 2** y las columnas de
       posición **0 a 1**. Muestra el resultado y su `shape`.
    4. Muestra el último pedido con `iloc`.
    5. Pon `id_pedido` como índice (`set_index`) y muestra con `loc` el pedido
       `"P-007"`.

    En «Tu respuesta»: ¿por qué los apartados 2 y 3 tienen distinto número de
    filas? ¿Qué diferencia hay entre `pedidos["producto"]` y
    `pedidos[["producto"]]`?
    """)
    return


@app.cell
def _(pedidos):
    # Trabaja con esta copia de pedidos
    tabla_ej3 = pedidos.copy()

    # 1. Una columna y varias columnas
    _producto = tabla_ej3["producto"]
    _df_columnas = tabla_ej3[["producto", "cantidad", "precio_unitario"]]

    print(f"Producto -> tipo: {type(_producto)}, shape: {_producto.shape}")
    print(f"DataFrame -> tipo: {type(_df_columnas)}, shape: {_df_columnas.shape}")

    # 2. loc: por etiqueta (el final se incluye)
    _columnas_loc = tabla_ej3.loc[0:2, ["id_pedido", "ciudad"]]

    print(_columnas_loc)
    print(f"shape -> {_columnas_loc.shape}")

    # 3. iloc: por posición (el final se excluye)
    _columnas_iloc = tabla_ej3.iloc[0:2, 0:1]

    print(_columnas_iloc)
    print(f"shape -> {_columnas_iloc.shape}")

    # 4. El último pedido
    _ultimo_pedido = tabla_ej3.iloc[-1]

    print(f"Último pedido:\n{_ultimo_pedido}")

    # 5. id_pedido como índice
    _id_pedido_indice = tabla_ej3.set_index("id_pedido")

    print(_id_pedido_indice.loc["P-007"])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    Porque con .loc se incluye el final del intervalo que ponemos, y con .iloc excluye el final del intervalo. Por lo tanto, gracias a eso podemos ver que tienen diferentes números de fila.

    La diferencia que encontramos entre pedidos["producto"] y pedidos[["producto"]] es que el primero nos va a devolver una Series y el segundo nos va a devolver un DataFrame de pandas.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Bloque 2 · Filtrar y transformar

    ## Ejercicio 4 · Filtrar y ordenar

    *Nivel: básico · Capítulo 1.5 · secciones 4.2 y 4.4*

    Un filtro es una **condición booleana** aplicada a la tabla: se queda con las
    filas donde es `True`. Usa `&` (y), `|` (o) y paréntesis en cada condición.

    **Se pide**, con `tabla_ej4` (una copia de `pedidos`):

    1. ¿Cuántos pedidos son del canal `online`?
    2. Muestra el `id_pedido` y el `producto` de los pedidos **online de Madrid**
       con `cantidad` de **2 o más**.
    3. ¿Cuántos pedidos son de **Madrid o Sevilla**? Usa `isin`.
    4. Muestra cuántos clientes tienen entre **30 y 40 años** (ambos incluidos),
       con `between`.
    5. Muestra los **tres clientes más jóvenes** (`id_pedido` y `edad_cliente`)
       ordenando con `sort_values`.

    En «Tu respuesta»: ¿por qué `pedidos[pedidos["canal"] == "online"]` lleva
    `pedidos` dos veces? ¿Dónde aparecen los pedidos sin edad en el apartado 4 y
    en el 5?
    """)
    return


@app.cell
def _(pedidos):
    # Trabaja con esta copia de pedidos
    tabla_ej4 = pedidos.copy()

    # 1. Pedidos online
    _pedidos_online = tabla_ej4["canal"] == "online"

    print(f"Total de pedidos online -> {sum(_pedidos_online)}")
    # 2. Madrid, online y cantidad >= 2
    _pedidos_online_madrid = tabla_ej4.loc[(tabla_ej4["canal"] == "online") & (tabla_ej4["ciudad"] == "Madrid") & (tabla_ej4["cantidad"] >= 2)]

    print(f"Pedidos Madrid:\nid_productos: {_pedidos_online_madrid["id_pedido"].tolist()}, productos: {_pedidos_online_madrid["producto"].tolist()}")

    # 3. Madrid o Sevilla
    _pedidos_madrid_sevilla = tabla_ej4[tabla_ej4["ciudad"].isin(["Madrid", "Sevilla"])]

    print(f"Pedidos de Madrid o Sevilla -> {len(_pedidos_madrid_sevilla)}")

    # 4. Edad entre 30 y 40
    _edad_clientes = tabla_ej4[tabla_ej4["edad_cliente"].between(30, 40)]

    print(f"Cantidad de clientes con edad entre 30 y 40 -> {len(_edad_clientes)}")

    # 5. Los tres más jóvenes
    _clientes_jovenes = tabla_ej4.sort_values("edad_cliente", ascending=True)[["id_pedido", "edad_cliente"]].head(3)

    print(f"3 clientes más jóvenes:\n{_clientes_jovenes}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    El pedidos interior (pedidos["canal"] == "online") selecciona la columna "canal" y la compara elemento a elemento con "online", devolviendo una Serie booleana (una máscara de True/False para cada fila), mientras que el pedidos exterior (pedidos[...]) utiliza esa máscara booleana para filtrar el DataFrame, devolviendo solo las filas donde la condición es True.

    En el apartado 4 no aparecen porque quedan descartados. En Pandas, las comparaciones con NaN devuelven False, por lo que between evalúa a False para esas filas y el filtro las excluye.

    En el apartado 5 por defecto , sort_values coloca los valores NaN al final de la tabla ordenada. Al tomar luego las 3 primeras filas con .head(3), los pedidos sin edad quedan abajo y no interfieren con los 3 más jóvenes.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 5 · Columnas nuevas

    *Nivel: básico · Capítulo 1.5 · sección 5*

    Se crea una columna nueva a partir de otras con una sola operación, sin
    bucles. Trabaja sobre una **copia**: `pedidos_ej5 = pedidos.copy()`.

    **Se pide:**

    1. Crea `total` = `cantidad` × `precio_unitario`. Muestra `id_pedido` y
       `total` de las 3 primeras filas.
    2. Crea `pedido_grande` (`True` si `total` es **100 o más**) y cuenta cuántos
       hay.
    3. Crea `tramo` con `pd.cut`: de 0 a 50 `"bajo"`, de 50 a 100 `"medio"`, de
       100 a 200 `"alto"` y más de 200 `"muy alto"`. Muestra cuántos pedidos hay
       en cada tramo.
    4. Muestra los **tres pedidos con mayor `total`** (`id_pedido`, `producto` y
       `total`) con `nlargest`.
    5. Comprueba que `pedidos` **no** tiene la columna `total`.

    En «Tu respuesta»: ¿en qué tramo cae un pedido de exactamente 100 €? ¿Por qué
    `pedidos` no ha cambiado?
    """)
    return


@app.cell
def _(pd, pedidos):
    # Trabaja sobre una copia
    pedidos_ej5 = pedidos.copy()

    # 1. total
    _total = pedidos_ej5["cantidad"] * pedidos_ej5["precio_unitario"]

    print(f"id_pedido -> {pedidos_ej5["id_pedido"].head(3).tolist()}, total -> {_total.head(3).tolist()}")

    # 2. pedido_grande
    _pedido_grande = _total >= 100

    print(f"Total pedidos grandes -> {_pedido_grande.sum()}")

    # 3. tramo con pd.cut
    _tramo = pd.cut(
        _total,
        bins=[0, 50, 100, 200, float("inf")],
        labels=["bajo", "medio", "alto", "muy alto"]
    )

    print(f"Total tramos:\n{_tramo.value_counts()}")

    # 4. Los tres mayores
    _mayores = pedidos_ej5.assign(total=_total).nlargest(3, "total")[
        ["id_pedido", "producto", "total"]
    ]
    print(f"3 totales mayores:\n{_mayores}")

    # 5. El original no cambia
    try:
        print(f"Columna total existente -> {pedidos["total"]}")
    except:
        print("La columna total no existe en pedidos")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    Por defecto, pd.cut usa right=True, por tanto, 100 € entra en el tramo "medio" ((50, 100]), mientras que "alto" empieza estrictamente por encima de 100 ((100, 200]).

    Pedidos no ha cambiado porque partimos de una copia independiente y todas las transformaciones se aplicaron sobre esa copia o sobre variables nuevas sin modificar el DataFrame original pedidos.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 6 · Texto y fechas

    *Nivel: medio · Capítulo 1.5 · sección 6*

    Los datos reales vienen con mayúsculas y espacios inconsistentes, y las
    fechas llegan como texto. Si no se corrigen, `"madrid"` y `"Madrid "` son
    **dos ciudades distintas**. Trabaja con `registros_ej6`, una copia de
    `registros`.

    **Se pide:**

    1. Crea `ciudad_limpia` quitando espacios (`strip`) y poniendo la inicial en
       mayúscula (`title`). Muestra cuántas ciudades distintas hay (`nunique`)
       **antes** y **después**.
    2. Cuenta cuántos productos son **teclados** con `str.contains`
       (sin distinguir mayúsculas).
    3. Convierte `fecha_pedido` a fecha con `pd.to_datetime` y
       `format="%Y-%m-%d"`. Muestra el `dtype`.
    4. Crea `mes` y `dia_semana` (0 = lunes) con `.dt`. Muestra la tabla.
    5. Muestra cuántos **días** pasan entre el primer y el último pedido.

    En «Tu respuesta»: ¿por qué conviene convertir las fechas en vez de dejarlas
    como texto? ¿Qué pasaría en un `groupby("ciudad")` sin limpiar?
    """)
    return


@app.cell
def _(pd):
    # Datos del ejercicio (no los modifiques)
    registros = pd.DataFrame(
        {
            "ciudad": ["  madrid", "SEVILLA ", "Valencia", " madrid ", "sevilla"],
            "producto": [
                "Teclado USB", "Monitor 24", "teclado inalámbrico", "Webcam HD", "Ratón USB",
            ],
            "fecha_pedido": [
                "2026-01-15", "2026-02-03", "2026-02-20", "2026-03-08", "2026-03-30",
            ],
        }
    )
    registros_ej6 = registros.copy()

    # 1. Limpiar la ciudad
    print(f"Ciudades únicas -> {registros_ej6["ciudad"].nunique()}")
    _ciudad_limpia = registros_ej6["ciudad"].str.strip().str.title()
    print(f"Ciudades únicas -> {_ciudad_limpia.nunique()}")

    # 2. Cuántos teclados
    print(f"Cantidad teclados -> {sum(registros_ej6["producto"].str.title().str.contains("Teclado"))}")

    # 3. Convertir a fecha
    _fechas_pedidos = pd.to_datetime(registros_ej6["fecha_pedido"], format="%Y-%m-%d")
    print(f"dtype fechas pedidos -> {_fechas_pedidos.dtype}")

    # 4. Mes y día de la semana
    registros_ej6["mes"] = _fechas_pedidos.dt.month
    registros_ej6["dia_semana"] = _fechas_pedidos.dt.day_of_week
    print(f"Tabla con mes y día de la semana:\n{registros_ej6}")

    # 5. Días entre el primero y el último
    _dias = (_fechas_pedidos.max() - _fechas_pedidos.min()).days
    print(f"Días entre el primero y el último -> {_dias}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    Conviene más pasarlo a formato fecha porque vamos a trabajar con ellas y seguramente tengamos que compararlas o buscar diferencias entre ellas, por lo tanto, para este caso es mucho más fácil trabajar con fechas que con texto.

    Si usaramos groupby("ciudad"), lo que pasaría sería que se agruparían las ciudades que comparten exactamente el mismo nombre, en este caso saldrían mal las agrupaciones ya que no estariamos limpiando el formato.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Bloque 3 · Faltantes y resúmenes

    ## Ejercicio 7 · Valores faltantes

    *Nivel: medio · Capítulo 1.5 · sección 7*

    Antes de modelar hay que decidir qué hacer con los `NaN`: **dejarlos,
    imputarlos o eliminar** la fila. Trabaja con `pedidos_ej7`, una copia de
    `pedidos`.

    **Se pide:**

    1. Cuenta los faltantes de cada columna y el **porcentaje** de pedidos sin
       edad.
    2. Calcula la media de `edad_cliente` con Pandas y también con
       `.to_numpy().mean()`. Muestra las dos.
    3. Crea `edad_imputada` rellenando los faltantes con la **media**. Compara
       media y desviación de `edad_cliente` y de `edad_imputada`.
    4. Elimina las filas sin edad con `dropna(subset=...)`. Muestra cuántas filas
       quedan y la media de edad.
    5. Decide qué harías y escribe por qué.

    En «Tu respuesta»: justifica tu decisión (¿por qué crees que falta la edad?
    ¿qué pierdes con cada opción?). Explica también por qué las dos medias del
    apartado 2 son distintas.
    """)
    return


@app.cell
def _(pedidos):
    pedidos_ej7 = pedidos.copy()

    # 1. Faltantes por columna y porcentaje
    _faltantes = pedidos_ej7.isna().sum()
    print(f"Faltantes por columna:\n{_faltantes}")

    print(f"Porcentaje de pedidos sin edad -> {round(pedidos_ej7["edad_cliente"].isna().mean() * 100, 1)} %")

    # 2. Media con Pandas y con NumPy
    print(f"Media edad clientes con Pandas -> {pedidos_ej7["edad_cliente"].mean():.2f}")
    print(f"Media edad clientes con .to_numpy() -> {pedidos_ej7["edad_cliente"].to_numpy().mean()}")

    # 3. Imputar con la media
    _edad_imputada = pedidos_ej7["edad_cliente"].fillna(pedidos_ej7["edad_cliente"].mean())

    print(f"Media -> {pedidos_ej7["edad_cliente"].mean():.2f}")
    print(f"Desviación -> {pedidos_ej7["edad_cliente"].std():.2f}")

    print(f"Media imputada -> {_edad_imputada.mean():.2f}")
    print(f"Desviación imputada -> {_edad_imputada.std():.2f}")

    # 4. Eliminar las filas sin edad
    _pedidos_sin_edad = pedidos_ej7.dropna(subset=["edad_cliente"])

    print(f"Filas que quedan -> {len(_pedidos_sin_edad)}")
    print(f"Media de la edad -> {_pedidos_sin_edad["edad_cliente"].mean():.2f}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    Apartado 5 -> No conviene imputar a ciegas con la media sin revisar antes si la falta de edad tiene patrón, si hay pocos faltantes y no hay sesgo claro, dropna o imputar según grupo suele ser mejor que usar la media global, o bien mantener el NaN o añadir una columna indicadora de faltante si el modelo lo soporta y la ausencia en sí aporta señal.

    En datos de pedidos, la edad suele faltar porque es un campo opcional en el registro, por compras como invitado o por incidencias de captura en el formulario. Cada decisión tiene un coste:

    Dejar los NaN: No inventas datos ni pierdes filas de ventas, pero muchos modelos o algoritmos fallan si no admiten nulos o requieren preprocesado adicional.

    Imputar con la media: Conservas todas las filas, pero pierdes variabilidad real y puedes introducir sesgo si la ausencia de edad no es aleatoria.

    Eliminar filas: Mantienes la distribución real sin valores artificiales, pero pierdes volumen de datos.

    Por defecto, .mean() en Pandas ignora los valores faltantes, calculando el promedio solo sobre las edades existentes. En cambio, al hacer .to_numpy().mean() sobre una columna numérica con NaN , NumPy propaga el NaN en la media y devuelve nan.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 8 · Resumir con `groupby`

    *Nivel: medio · Capítulo 1.5 · secciones 8 y 10.1*

    `groupby` reparte las filas en **grupos** (por producto, por canal…) y resume
    cada grupo con una función (`sum`, `mean`, `count`…). La tabla `ventas`
    ya incluye la columna `total`.

    **Se pide:**

    1. Calcula los **ingresos** (suma de `total`) de cada **producto**, de mayor
       a menor.
    2. Para cada **canal**, calcula en una sola tabla el número de pedidos
       (`n_pedidos`) y el total medio (`total_medio`), con `agg` y nombres.
    3. Calcula los ingresos por **ciudad y canal** con `groupby` de dos claves.
    4. Obtén lo mismo con `pivot_table`: ciudades en filas, canales en columnas.
    5. *Ampliación (opcional).* Con `transform`, crea `peso_ciudad` (el total de
       cada pedido dividido por el total de su ciudad) y comprueba que en cada
       ciudad suma 1.

    En «Tu respuesta»: ¿qué producto aporta más ingresos? ¿Qué ciudad vende más
    en tienda? ¿Por qué hay que ser prudente con estas conclusiones?
    """)
    return


@app.cell
def _(pedidos):
    # Datos del ejercicio (no los modifiques)
    ventas = pedidos.assign(total=pedidos["cantidad"] * pedidos["precio_unitario"])

    # 1. Ingresos por producto
    _ingresos = ventas.groupby("producto")["total"].sum().round(2).sort_values(ascending=False)
    print(f"Ingresos de cada producto:\n{_ingresos}")

    # 2. Pedidos y total medio por canal
    _resumen_canal = ventas.groupby("canal").agg(
        n_pedidos = ("id_pedido", "count"),
        total_medio = ("total", "mean")
    )

    print(f"Resumen canal:\n{_resumen_canal}")

    # 3. Dos claves
    _ingresos_por_ciudad_y_canal = ventas.groupby(["ciudad", "canal"])["total"].sum().round(2)
    print(f"Ingresos por ciudad y canal:\n{_ingresos_por_ciudad_y_canal}")

    # 4. La misma información como tabla de doble entrada
    _ingresos_por_ciudad_y_canal_pivot_table = ventas.pivot_table(index="ciudad", columns="canal", values="total", aggfunc="sum")
    print(f"Ingresos por ciudad y canal con pivot_table:\n{_ingresos_por_ciudad_y_canal_pivot_table}")

    # 5. Ampliación (opcional): peso de cada pedido en su ciudad
    # Escribe aquí tu código
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    El producto que aporta más ingresos es el monitor. La ciudad que más vende en tienda es Valencia.

    Hay que ser prudentes con estas conclusiones porque los totales agregados no explican el porqué del rendimiento y pueden confundir si no se contextualizan: un resultado alto puede deberse a muchos pedidos pequeños, a pocos pedidos muy grandes o a datos sin filtrar, a diferencias de fechas, stock o presencia de canales y ciudades, o a valores faltantes que sesguen el resumen.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Bloque 4 · Combinar y preparar

    ## Ejercicio 9 · Unir tablas con `merge`

    *Nivel: medio · Capítulo 1.5 · sección 9*

    `productos` guarda el **coste** de cada producto. Hay que unirlo a `pedidos`
    por la clave `producto` para calcular márgenes. Fíjate en que **`Hub USB`
    no está** en `productos`.

    **Se pide:**

    1. Comprueba que `producto` es **única** en `productos` (`is_unique`). Une
       con `how="left"` y `validate="many_to_one"` en `pedidos_con_coste`.
       Muestra su `shape` y comprueba que **no** hay más filas que `pedidos`.
    2. Cuenta cuántos pedidos se quedan **sin coste** y de qué producto son.
    3. Repite la unión con `how="inner"`. Muestra el nº de filas y explica qué
       ha pasado con los pedidos del Hub USB.
    4. Crea `margen` = (`precio_unitario` − `coste_unitario`) × `cantidad` en
       `pedidos_con_coste`. Muestra el margen total.
    5. Une `pedidos` con `productos_repetido` (hay un producto duplicado) **sin**
       `validate` y muestra el nº de filas. Repite **con**
       `validate="many_to_one"` dentro de un `try/except pd.errors.MergeError`.
    6. *Ampliación (opcional).* Divide `pedidos` en `pedidos.iloc[:8]` y
       `pedidos.iloc[8:]` y apílalos con `pd.concat(..., ignore_index=True)`.
       Comprueba que la `shape` coincide con la de `pedidos`.

    En «Tu respuesta»: ¿qué diferencia hay entre `left` e `inner`? ¿Por qué
    puede ser peligroso unir con una clave repetida?
    """)
    return


@app.cell
def _(pd, pedidos):
    # Datos del ejercicio (no los modifiques)
    productos = pd.DataFrame(
        {
            "producto": ["Teclado", "Monitor", "Webcam", "Ratón", "Auriculares"],
            "categoria": ["Periféricos", "Pantallas", "Imagen", "Periféricos", "Audio"],
            "coste_unitario": [30.0, 120.0, 40.0, 12.0, 50.0],
        }
    )
    # «Teclado» está repetido por error
    productos_repetido = pd.concat([productos, productos.iloc[[0]]], ignore_index=True)

    # 1. Clave única y unión left
    print(f"Producto es único en productos -> {productos["producto"].is_unique}")

    _pedidos_con_coste = pedidos.merge(
        productos, on="producto", how="left", validate="many_to_one"
    )

    print(f"shape unión -> {_pedidos_con_coste.shape}")
    print(f"Mismas filas que pedidos -> {len(_pedidos_con_coste) == len(pedidos)}")

    # 2. Pedidos sin coste
    _sin_coste = _pedidos_con_coste[_pedidos_con_coste["coste_unitario"].isna()]
    print(f"Pedidos sin coste -> {len(_sin_coste)}")
    print(f"Productos sin coste -> {_sin_coste['producto'].unique().tolist()}")

    # 3. Unión inner
    _pedidos_con_coste_inner = pedidos.merge(
        productos, on="producto", how="inner", validate="many_to_one"
    )

    print(f"Número filas -> {_pedidos_con_coste_inner.shape[0]}")

    # Las filas de Hub USB han desaparecido porque inner solo cuenta con las claves que aparezcan en las dos tablas, en productos no está esta clave.

    # 4. Margen
    _pedidos_con_coste["margen"] = (_pedidos_con_coste["precio_unitario"] - _pedidos_con_coste["coste_unitario"]) * _pedidos_con_coste["cantidad"]
    print(f"Margen total -> {_pedidos_con_coste["margen"].sum()}")

    # 5. Clave repetida
    _union_clave_repetida = pedidos.merge(
        productos_repetido, on="producto", how="left"
    )

    print(f"Número filas -> {_union_clave_repetida.shape[0]}")

    try:
        _union_clave_repetida = pedidos.merge(
            productos_repetido, on="producto", how="left", validate="many_to_one"
        )
    except pd.errors.MergeError as error:
        print(f"Ha ocurrido un error de tipo: {error}")

    # 6. Ampliación (opcional): concat
    # Escribe aquí tu código
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    Las diferencias que encontramos entre left e inner es que inner coge solo las claves presentes en ambas tablas, y left coge todas las filas de la izquierda, las que no tienen pareja quedan con Nan.

    Es peligroso unir con claves repetidas porque esto puede generar registros duplicados no deseados.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 10 · Del DataFrame a `X` e `y`

    *Nivel: integrador · Capítulo 1.5 · sección 11*

    scikit-learn (Unidad 3) pide una matriz `X` de **características** y un
    vector `y` con el **objetivo**. Vas a preparar los datos para predecir si un
    pedido se **devuelve** (`devuelto`) a partir de la edad del cliente, la
    cantidad y el precio.

    **Se pide**, con `tabla_ej10` (una copia de `pedidos`):

    1. Quédate solo con los pedidos que tienen `edad_cliente` (**filtra
       primero**). Muestra cuántos quedan.
    2. Crea `X` con `edad_cliente`, `cantidad` y `precio_unitario`, e `y` con
       `devuelto`. Muestra sus `shape` y `dtypes`.
    3. Comprueba con `assert` que `X` e `y` tienen las mismas filas, que `X` no
       tiene faltantes y que comparten índice (`X.index.equals(y.index)`).
    4. Muestra qué fracción de pedidos se devuelve (`y.mean()`) y qué
       **porcentaje acertaría** un «modelo» que dijera siempre «no se devuelve».
    5. Convierte `X` e `y` a arrays de NumPy con `.to_numpy()` y muestra su
       `shape` y `dtype`.

    En «Tu respuesta»: ¿por qué **no** sería buena idea usar `total` como
    objetivo? ¿Por qué se filtra **antes** de separar `X` e `y`? ¿Qué te dice el
    apartado 4 sobre cómo evaluar un modelo?
    """)
    return


@app.cell
def _(pedidos):
    # Trabaja con esta copia de pedidos
    tabla_ej10 = pedidos.copy()

    # 1. Filtrar primero
    _pedidos_con_edad = tabla_ej10.dropna(subset=["edad_cliente"])
    print(f"Pedidos con edad_cliente -> {len(_pedidos_con_edad)}")

    # 2. X e y
    X = _pedidos_con_edad[["edad_cliente", "cantidad", "precio_unitario"]]
    y = _pedidos_con_edad["devuelto"]

    print(f"X -> shape: {X.shape}, dtypes: {X.dtypes}")
    print(f"y -> shape: {y.shape}, dtypes: {y.dtypes}")

    # 3. Comprobaciones
    assert X.shape[0] == y.shape[0], "X e y deberían de tener el mismo número de filas"
    assert X.isna().sum().sum() == 0, "X no debería de tener faltantes"
    assert X.index.equals(y.index), "X e y deberían de tener el mismo índice"

    # 4. Referencia: decir siempre «no se devuelve»
    print(f"Fracción de pedidos que se devulve -> {y.mean():.2f}")
    print(f"Porcentaje de un modelo para decir no se devuelve -> {(1 - y.mean()) * 100:.2f} %")

    # 5. A NumPy
    X_numpy = X.to_numpy()
    y_numpy = y.to_numpy()

    print(f"X numpy -> shape: {X_numpy.shape}, dtype: {X_numpy.dtype}")
    print(f"y numpy -> shape: {y_numpy.shape}, dtype: {y_numpy.dtype}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    Porque el objetivo del problema es predecir si un pedido se devuelve, no su importe.

    Se filtra antes para mantener X e y alineados fila a fila. Si filtraras después sobre X sin filtrar y, se desajustarían las correspondencias entre cada pedido y su etiqueta real.

    El apartado 4 te dice que las clases están desbalanceadas,por lo que un modelo trivial que siempre responda «no se devuelve» ya acierta cerca del 77 %.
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
    - [ ] No he modificado `pedidos` (he trabajado con `.copy()`).
    - [ ] He comprobado la `shape` de los resultados importantes.
    - [ ] Mi código tiene comentarios donde la lógica no es evidente.
    """)
    return


if __name__ == "__main__":
    app.run()
