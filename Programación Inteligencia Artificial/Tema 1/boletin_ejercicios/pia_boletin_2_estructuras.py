# /// script
# requires-python = ">=3.14"
# dependencies = [
#     "marimo>=0.23.3",
# ]
# ///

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
    # Boletín 2 · Estructuras de datos, funciones y cadenas

    **Programación de IA · Unidad 1 · Capítulos 1.6 a 1.9**
    (listas y tuplas, diccionarios y conjuntos, funciones y cadenas)

    Este boletín tiene **10 ejercicios**. Los tres primeros trabajan listas y
    tuplas; el cuarto y el quinto, diccionarios y conjuntos; del sexto al octavo,
    funciones; el noveno, cadenas; y el décimo combina todo lo anterior.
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
    3. En algunos ejercicios, una celda **«Tu respuesta»**: es texto en Markdown.
       Haz **doble clic** sobre ella para editarla y escribe tu explicación.

    **Reglas de marimo que debes conocer.**

    - En marimo **un nombre solo puede crearse en una celda**: eso incluye
      variables, variables de un `for`, funciones y clases. Si dos celdas crean el
      mismo nombre, marimo marca un error. La solución es usar nombres distintos en
      cada ejercicio o empezar el nombre por `_` (`_total`), que lo deja como
      privado de esa celda.
    - **No modifiques** las variables de datos que aparecen al principio de cada
      celda, salvo que el enunciado lo pida.
    - Muestra los resultados con `print()`. Aparecen en la salida de la celda.
    - No uses `input()`: los datos que "escribiría una persona" ya están en
      variables.
    - La **primera celda** (`import marimo as mo`) es necesaria para que
      funcionen las celdas de texto: no la borres ni la modifiques. En VS Code
      se ve aunque esté marcada como oculta.
    - Antes de entregar, comprueba que **no queda ninguna celda con error**.

    **Qué se valora.** Cada ejercicio puntúa sobre 1 punto. Se valora que el
    resultado sea correcto, que el código esté **comentado y sea legible** (nombres
    descriptivos) y que **justifiques** las decisiones cuando el enunciado lo pide.
    Un resultado correcto sin explicación no obtiene la puntuación completa.

    **Entrega.** Guarda el archivo y entrégalo en la tarea correspondiente de Moodle.

    **Ampliaciones.** Los apartados marcados como *Ampliación (opcional)* no son
    necesarios para entregar el boletín.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Bloque 1 · Listas y tuplas

    ## Ejercicio 1 · Los pedidos del día

    *Nivel: básico · Capítulo 1.6*

    La caja de TechShop ha registrado los importes de los pedidos del día en una
    lista, en el orden en que llegaron.

    **Se pide**, en este orden (la lista se va modificando):

    1. Muestra el **primer** importe, el **último** (con índice negativo) y los
       **tres primeros** (con un rebanado).
    2. Muestra la lista en **orden inverso** con un rebanado, sin modificarla.
    3. Actualiza la lista: llega un pedido de `75.00` (añádelo **al final**),
       otro de `15.00` que debe quedar en la **posición 2** (insértalo) y se anula
       el pedido de `59.90` (elimínalo por su valor). Muestra la lista y su
       longitud.
    4. Con la lista ya actualizada, muestra el total, la media (con dos decimales),
       el mayor y el menor.
    5. Muestra un **ranking** con los tres importes mayores, de mayor a menor,
       **sin modificar** la lista. Comprueba que la lista conserva su orden.

    En «Tu respuesta»: ¿qué valor devuelve `lista.sort()`? ¿Por qué escribir
    `ranking = importes_dia.sort()` es un error típico y qué tendría `ranking`?
    """)
    return


@app.cell
def _():
    # Datos del ejercicio (no los modifiques)
    importes_dia = [43.96, 186.45, 59.90, 312.00, 27.50, 94.38]

    # 1. Primero, último y tres primeros
    print(importes_dia[0])
    print(importes_dia[-1])
    print(importes_dia[0:3])

    # 2. Orden inverso sin modificar la lista
    print(importes_dia[::-1])

    # 3. Actualizar la lista
    importes_dia.append(75.00)
    importes_dia.insert(1, 15.00)
    importes_dia.remove(59.9)
    print(f"Lista: {importes_dia} Longitud de la lista: {len(importes_dia)}")

    # 4. Resumen
    print(f"Total: {sum(importes_dia)}")
    print(f"Media: {sum(importes_dia) / len(importes_dia)}")
    print(f"Mayor: {max(importes_dia)}")
    print(f"Menor: {min(importes_dia)}")

    # 5. Ranking sin modificar la lista
    ranking = sorted(importes_dia, reverse=True)
    print(ranking[0:3])
    print(importes_dia)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    Lista.sort() devolvería "None" como valor, ya que lo que hace es cambiar el orden de la lista original y devolver None. Escribir ranking = importes_dia.sort() sería un error ya que esto haría que se cambie el orden en la lista original, ranking tendría almacenado None, ya que es lo que devuelve .sort()
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 2 · ¿Copia o referencia? Y tuplas

    *Nivel: medio · Capítulo 1.6*

    Un compañero ha escrito este código para calcular los precios de una oferta del
    10 %, pero después de ejecutarlo **los precios originales también han
    cambiado**:

    ```python
    precios = [100.0, 250.0, 80.0]
    precios_oferta = precios
    for posicion in range(len(precios_oferta)):
        precios_oferta[posicion] = precios_oferta[posicion] * 0.9
    print(precios)         # los originales han cambiado
    ```

    **Se pide:**

    1. Explica en «Tu respuesta» por qué ocurre.
    2. Escribe una versión correcta con `.copy()` y un bucle. Muestra las dos
       listas y comprueba con `is` que son objetos distintos.
    3. Escribe otra versión correcta con una *comprehension* que cree la lista de
       oferta (redondea a dos decimales). Muestra las dos listas.
    4. Un producto se guarda como tupla `(código, nombre, precio)`. **Desempaquétala**
       en tres variables y crea una **nueva** tupla con el precio subido un 10 %.

    En «Tu respuesta»: ¿qué error produce `producto[2] = 27.0` y por qué una tupla
    es adecuada para registrar un producto del catálogo? (No ejecutes esa línea.)
    """)
    return


@app.cell
def _():
    # Datos del ejercicio (no los modifiques)
    precios_originales = [100.0, 250.0, 80.0]
    producto_catalogo = ("TS-0042", "Ratón inalámbrico", 24.90)

    # 2. Copia con .copy() y un bucle
    # Escribe aquí tu código

    # 3. Con una comprehension
    # Escribe aquí tu código

    # 4. Desempaquetar y crear una tupla nueva
    # Escribe aquí tu código
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    *(Escribe aquí tu respuesta. Haz doble clic en esta celda para editarla.)*
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 3 · El catálogo en tres listas

    *Nivel: medio · Capítulo 1.6*

    Tres listas paralelas describen el catálogo: la posición `i` de cada lista
    corresponde al mismo producto.

    **Se pide**, con *comprehensions* cuando se indique:

    1. `precios_iva`: lista con cada precio más el 21 % de IVA, redondeado a dos
       decimales (*comprehension*).
    2. `productos_caros`: lista de los nombres de los productos que cuestan más de
       100 € (*comprehension* con `if`, y `zip` para recorrer nombres y precios).
    3. Con `enumerate` (empezando en 1), muestra el catálogo así:
       `1. teclado · 43.96 €`.
    4. `sin_existencias`: lista de los productos con 0 existencias (usa `zip`).
    5. Con `any` y `all`: ¿hay algún producto de más de 300 €? ¿Todos los precios
       son mayores que cero? Muestra los dos resultados.

    En «Tu respuesta»: ¿qué ocurriría con el apartado 4 si `existencias` tuviera
    solo 4 valores? ¿Por qué puede ser peligroso?
    """)
    return


@app.cell
def _():
    # Datos del ejercicio (no los modifiques)
    nombres_catalogo = ["teclado", "monitor", "webcam", "portátil", "hub"]
    precios_catalogo = [43.96, 186.45, 59.90, 312.00, 27.50]
    existencias_catalogo = [12, 0, 5, 3, 0]

    # 1. Precios con IVA
    # Escribe aquí tu código

    # 2. Productos de más de 100 €
    # Escribe aquí tu código

    # 3. Catálogo numerado
    # Escribe aquí tu código

    # 4. Productos sin existencias
    # Escribe aquí tu código

    # 5. any y all
    # Escribe aquí tu código
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    *(Escribe aquí tu respuesta. Haz doble clic en esta celda para editarla.)*
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Bloque 2 · Diccionarios y conjuntos

    ## Ejercicio 4 · Contar, acumular y agrupar

    *Nivel: medio · Capítulo 1.7*

    La tabla de pedidos de la semana es una **lista de diccionarios**: cada pedido
    tiene `cliente`, `producto`, `importe` y `dia`.

    **Se pide:**

    1. `gasto_por_cliente`: diccionario `cliente → total gastado` (acumular).
    2. `pedidos_por_dia`: diccionario `día → número de pedidos` (contar).
    3. `productos_por_cliente`: diccionario `cliente → lista de productos`
       comprados, en orden de llegada (agrupar).
    4. El cliente que **más** ha gastado y su gasto (con `max` y `key=`).
    5. El gasto de `"Eva"`, que no ha comprado, sin que el programa falle: muestra
       `0.0`.

    En «Tu respuesta»: ¿por qué en los apartados 1 y 2 se usa `get` con un valor
    por defecto? ¿Qué pasaría en el apartado 5 con `gasto_por_cliente["Eva"]`?
    """)
    return


@app.cell
def _():
    # Datos del ejercicio (no los modifiques)
    pedidos_semana = [
        {"cliente": "Ana", "producto": "teclado", "importe": 43.96, "dia": "lunes"},
        {"cliente": "Luis", "producto": "monitor", "importe": 186.45, "dia": "lunes"},
        {"cliente": "Ana", "producto": "hub", "importe": 27.50, "dia": "martes"},
        {"cliente": "Marta", "producto": "webcam", "importe": 59.90, "dia": "martes"},
        {"cliente": "Jon", "producto": "portátil", "importe": 312.00, "dia": "martes"},
        {"cliente": "Luis", "producto": "hub", "importe": 27.50, "dia": "miércoles"},
        {"cliente": "Ana", "producto": "teclado", "importe": 43.96, "dia": "miércoles"},
    ]

    # 1. Gasto por cliente
    # Escribe aquí tu código

    # 2. Pedidos por día
    # Escribe aquí tu código

    # 3. Productos por cliente
    # Escribe aquí tu código

    # 4. Mejor cliente
    # Escribe aquí tu código

    # 5. Cliente sin pedidos
    # Escribe aquí tu código
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    *(Escribe aquí tu respuesta. Haz doble clic en esta celda para editarla.)*
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 5 · Conjuntos y elección de estructura

    *Nivel: medio · Capítulo 1.7*

    TechShop registra qué clientes compran cada día. Las listas **pueden tener
    repetidos** (un cliente puede comprar dos veces el mismo día).

    **Se pide:**

    1. Convierte cada lista en un conjunto y muestra, para cada día, el número de
       **pedidos** (longitud de la lista) y el de **clientes distintos**
       (longitud del conjunto).
    2. Clientes que compraron el lunes **y** el martes.
    3. Clientes que compraron **algún** día de los tres.
    4. Clientes que compraron **solo** el lunes (ni el martes ni el miércoles).
    5. Clientes que compraron el lunes **o** el martes, pero **no ambos**.
    6. En «Tu respuesta», completa la tabla: para cada pregunta, indica qué
       estructura usarías (lista, tupla, diccionario o conjunto) y por qué.
    """)
    return


@app.cell
def _():
    # Datos del ejercicio (no los modifiques)
    compras_lunes = ["Ana", "Luis", "Ana", "Eva"]
    compras_martes = ["Luis", "Marta", "Jon", "Luis"]
    compras_miercoles = ["Ana", "Jon", "Marta"]

    # 1. Conjuntos y comparación de longitudes
    # Escribe aquí tu código

    # 2 a 5. Operaciones con conjuntos
    # Escribe aquí tu código
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    | Pregunta | Estructura | Por qué |
    |---|---|---|
    | Guardar los importes de la semana en el orden en que llegaron | … | … |
    | Saber a qué clientes hemos enviado un cupón, sin repetir ninguno | … | … |
    | Guardar la latitud y la longitud de una tienda | … | … |
    | Consultar el precio de un producto a partir de su nombre | … | … |
    | Contar cuántas reseñas ha recibido cada producto | … | … |
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Bloque 3 · Funciones

    ## Ejercicio 6 · Mostrar no es devolver

    *Nivel: básico · Capítulo 1.8*

    Esta función calcula un precio con IVA, pero **no se puede usar en un cálculo**:

    ```python
    def precio_con_iva(precio, iva=0.21):
        print(round(precio * (1 + iva), 2))


    total = precio_con_iva(100) + precio_con_iva(50)   # TypeError
    ```

    **Se pide:**

    1. Escribe una versión correcta de `precio_con_iva` que **devuelva** el valor,
       con una *docstring* de una línea y el IVA como parámetro con valor por
       defecto `0.21`. Calcula con ella `total` para 100 € y 50 € y muéstralo.
    2. Llámala una vez con un IVA del 10 %, pasándolo **por nombre**.
    3. Escribe `estado_stock(unidades)`, que **devuelva** `"Agotado"` si no hay
       unidades, `"Pocas unidades"` si hay 5 o menos y `"Disponible"` en otro caso.
       Usa `return` en cada caso (sin variable auxiliar). Pruébala con 0, 3 y 20.
    4. Escribe `resumen_importes(importes)`, que devuelva **dos valores**: el total y
       la media. Recíbelos con desempaquetado y muéstralos.
    5. Escribe **dos `assert`** que comprueben `precio_con_iva` y uno que compruebe
       `estado_stock`.

    En «Tu respuesta»: ¿qué recibe `total` en el código original y por qué da
    error? ¿Qué diferencia hay entre `print` y `return`?
    """)
    return


@app.cell
def _():
    # Datos del ejercicio (no los modifiques)
    importes_resumen = [43.96, 186.45, 59.90]

    # 1. precio_con_iva
    # Escribe aquí tu código

    # 2. Con otro IVA, por nombre
    # Escribe aquí tu código

    # 3. estado_stock
    # Escribe aquí tu código

    # 4. resumen_importes
    # Escribe aquí tu código

    # 5. Comprobaciones con assert
    # Escribe aquí tu código
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    *(Escribe aquí tu respuesta. Haz doble clic en esta celda para editarla.)*
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 7 · Refactorizar: no repitas código

    *Nivel: medio · Capítulo 1.8*

    La caja calcula el total de tres pedidos copiando el mismo código tres veces.
    La regla es: si el subtotal supera 50 €, se aplica un 5 % de descuento; después
    se añade el 21 % de IVA y se redondea a dos decimales.

    **Se pide:**

    1. Escribe una función `total_pedido(precio, unidades, ...)` que aplique esa
       regla. El umbral del descuento (`50`), el descuento (`0.05`) y el IVA
       (`0.21`) deben ser **parámetros con valor por defecto**. Incluye docstring.
    2. Calcula con ella los totales de los tres pedidos y guárdalos en
       `total_a_func`, `total_b_func` y `total_c_func`.
    3. Comprueba con `assert` que son **exactamente iguales** a los totales del
       código original, y muestra `Refactorización correcta`.

    En «Tu respuesta»: ¿qué ventaja concreta tiene tu versión si mañana la regla
    del descuento pasa del 5 % al 8 %? ¿Qué ha cambiado y qué se ha mantenido en la
    refactorización?
    """)
    return


@app.cell
def _():
    # Código original (repetido). No lo modifiques.
    precio_a = 24.90
    unidades_a = 3
    subtotal_a = precio_a * unidades_a
    if subtotal_a > 50:
        subtotal_a = subtotal_a * 0.95
    total_a = round(subtotal_a * 1.21, 2)

    precio_b = 12.50
    unidades_b = 2
    subtotal_b = precio_b * unidades_b
    if subtotal_b > 50:
        subtotal_b = subtotal_b * 0.95
    total_b = round(subtotal_b * 1.21, 2)

    precio_c = 99.90
    unidades_c = 1
    subtotal_c = precio_c * unidades_c
    if subtotal_c > 50:
        subtotal_c = subtotal_c * 0.95
    total_c = round(subtotal_c * 1.21, 2)

    print("Originales:", total_a, total_b, total_c)

    # Tu refactorización
    # Escribe aquí tu código
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    *(Escribe aquí tu respuesta. Haz doble clic en esta celda para editarla.)*
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 8 · Ámbito y la trampa de la lista por defecto

    *Nivel: medio · Capítulo 1.8*

    **Parte A · Ámbito.** Lee el código de la celda, **predice** qué mostrarán los
    dos `print` y escribe tu predicción en el comentario. Después ejecuta y
    explica el resultado.

    **Parte B · La lista por defecto.** La función `registrar_venta_mala` de la
    celda guarda las ventas de un día en una lista que es su valor por defecto.
    Llámala para dos días distintos y observa qué ocurre. Después:

    1. Explica en «Tu respuesta» el fallo.
    2. Escribe `registrar_venta` corregida (con `None` como valor por defecto) y
       demuestra con dos llamadas que cada día tiene su propia lista.
    """)
    return


@app.cell
def _():
    # Parte A · Ámbito
    descuento_global = 0.10


    def aplicar_oferta(precio):
        descuento_global = 0.20
        return precio * (1 - descuento_global)


    # Predicción de los dos valores:
    # (escribe aquí tu predicción)
    print(aplicar_oferta(100), descuento_global)


    # Parte B · La lista por defecto
    def registrar_venta_mala(importe, ventas=[]):
        ventas.append(importe)
        return ventas


    dia_lunes = registrar_venta_mala(20.0)
    dia_martes = registrar_venta_mala(35.0)
    print("Lunes:", dia_lunes)
    print("Martes:", dia_martes)

    # Versión corregida
    # Escribe aquí tu código
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    *(Escribe aquí tu respuesta. Haz doble clic en esta celda para editarla.)*
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Bloque 4 · Cadenas

    ## Ejercicio 9 · Analizar reseñas

    *Nivel: medio · Capítulo 1.9*

    TechShop ha recibido cuatro reseñas con espacios sobrantes, mayúsculas y signos
    de puntuación.

    **Se pide:**

    1. Escribe `normalizar(texto)`, que devuelva el texto sin espacios en los
       extremos, en minúsculas y **sin** los signos `. , ; ! ¡ ? ¿`.
    2. Con `split` y un diccionario, cuenta las palabras de **todas** las reseñas
       ya normalizadas, ignorando las de `palabras_vacias`.
    3. Muestra las **tres** palabras más frecuentes con su recuento, ordenadas de
       mayor a menor recuento y, si empatan, por orden alfabético. Para ordenar,
       puedes usar `sorted(conteo.items(), key=lambda par: (-par[1], par[0]))`
       (es una ampliación del capítulo 1.8: puedes copiarla).
    4. Cuenta cuántas reseñas contienen alguna de las palabras de queja
       (`roto`, `tarde`, `mal`), usando `any`.

    En «Tu respuesta»: ¿por qué hay que normalizar **antes** de contar? ¿Cuántas
    palabras distintas habría contado sin normalizar? ¿Por qué `palabras_vacias` es
    un conjunto?
    """)
    return


@app.cell
def _():
    # Datos del ejercicio (no los modifiques)
    resenas = [
        "  Muy buen teclado, llegó rápido.  ",
        "El monitor LLEGÓ roto... ¡Muy mal!",
        "buen precio y buen envío",
        "Teclado MUY bueno; el envío, tarde.",
    ]
    palabras_vacias = {"el", "y", "muy"}
    palabras_queja = ("roto", "tarde", "mal")

    # 1. Normalizar
    # Escribe aquí tu código

    # 2. Contar palabras
    # Escribe aquí tu código

    # 3. Las tres más frecuentes
    # Escribe aquí tu código

    # 4. Reseñas con queja
    # Escribe aquí tu código
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    *(Escribe aquí tu respuesta. Haz doble clic en esta celda para editarla.)*
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 10 · El parte de pedidos (ejercicio integrador)

    *Nivel: integrador · Capítulos 1.6 a 1.9*

    Soporte recibe los pedidos como líneas de texto con campos separados por `|`,
    con espacios y mayúsculas irregulares. El importe usa coma decimal y el símbolo
    del euro, y las unidades van pegadas al producto (`teclado x2`):

    ```text
    TS-0042 | ana garcía | teclado x2 | 43,96 €
    ```

    El último campo es el **precio de una unidad**.

    **Se pide:**

    1. `convertir_importe(texto)`: recibe `"43,96 €"` y devuelve `43.96` (`float`).
    2. `parsear_linea(linea)`: devuelve un diccionario con `codigo`, `cliente`
       (con la primera letra de cada palabra en mayúscula), `producto`, `unidades`
       (`int`), `precio_unitario` (`float`) y `total` (redondeado a 2 decimales).
       Usa `split("|")`, `strip`, `title` y `partition`.
    3. `registros`: lista con el resultado de `parsear_linea` para todas las líneas.
    4. `gasto_por_cliente`: diccionario `cliente → total`.
    5. Una tabla con f-strings, una fila por pedido, con estas anchuras: código (8),
       cliente (14), producto (10), unidades (3, a la derecha) y total (9, a la
       derecha, con dos decimales), seguido de ` €`. Después, el gasto de cada
       cliente.

    **Ampliación (opcional).** Valida el código con `re.fullmatch(r"TS-\d{4}", ...)`
    y descarta las líneas que no cumplan.

    En «Tu respuesta»: indica qué estructura has usado en cada paso (lista,
    diccionario, tupla…) y por qué, y qué función tiene cada una de las dos
    funciones que has escrito.
    """)
    return


@app.cell
def _():
    # Datos del ejercicio (no los modifiques)
    lineas_parte = [
        "TS-0042 | ana garcía | teclado x2 | 43,96 €",
        "TS-0043|LUIS PÉREZ|monitor x1|186,45 €",
        "TS-0044 | marta ruiz | hub x3 | 27,50 €",
        "TS-0045 | ana garcía | webcam x1 | 59,90 €",
    ]

    # 1 y 2. Funciones
    # Escribe aquí tu código

    # 3. Registros
    # Escribe aquí tu código

    # 4. Gasto por cliente
    # Escribe aquí tu código

    # 5. Tabla
    # Escribe aquí tu código
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    *(Escribe aquí tu respuesta. Haz doble clic en esta celda para editarla.)*
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Antes de entregar

    - [ ] He rellenado `alumno` al principio.
    - [ ] No queda ninguna celda con error.
    - [ ] He escrito la respuesta en las celdas «Tu respuesta» donde se pide.
    - [ ] Mis funciones tienen docstring y nombres descriptivos.
    - [ ] Mi código tiene comentarios donde la lógica no es evidente.
    """)
    return


if __name__ == "__main__":
    app.run()
