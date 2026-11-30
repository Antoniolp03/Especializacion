import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Boletín 1 · Fundamentos de Python

    **Programación de IA · Unidad 1 · Capítulos 1.2 a 1.5**
    (variables y tipos, operadores y expresiones, condicionales y bucles)

    Este boletín tiene **10 ejercicios**. Los cuatro primeros repasan variables,
    tipos y operadores; los tres siguientes, las decisiones con `if`; y los tres
    últimos, los bucles. El último ejercicio los combina todos.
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
    # Bloque 1 · Variables y tipos

    ## Ejercicio 1 · El ticket de compra

    *Nivel: básico · Capítulo 1.2*

    Un cliente de TechShop ha comprado tres ratones inalámbricos. El programa de
    caja guarda estos datos en variables (ya están escritas en la celda de abajo):

    | Variable | Contenido |
    |---|---|
    | `producto` | nombre del artículo |
    | `precio_unitario` | precio de una unidad, en euros |
    | `unidades` | cuántas unidades se compran |
    | `es_socio` | si el cliente es socio |

    **Se pide:**

    1. Calcula el `subtotal` (precio por unidades) y guárdalo en una variable.
    2. Muestra una línea de ticket con una f-string, con este formato (los
       importes con dos decimales; para ello escribe `{subtotal:.2f}` dentro de
       las llaves):

       ```text
       <producto> → <unidades> uds × <precio> € = <subtotal> €
       ```

    3. Muestra el **tipo** de cada una de las cinco variables (`producto`,
       `precio_unitario`, `unidades`, `es_socio` y `subtotal`), una por línea.

    En la celda «Tu respuesta» explica: ¿de qué tipo es `subtotal` y por qué, si
    `unidades` es un entero? ¿Qué ocurriría si `unidades` fuese el **texto** `"3"`
    en lugar del número `3`? Indica el tipo de error y por qué Python no lo
    convierte por su cuenta.
    """)
    return


@app.cell
def _():
    # Datos del ejercicio (no los modifiques)
    producto = "Ratón inalámbrico"
    precio_unitario = 24.90
    unidades = 3
    es_socio = False

    # 1. Subtotal
    subtotal = precio_unitario * unidades

    # 2. Línea de ticket
    print(f"{producto} -> {unidades} uds x {precio_unitario} € = {subtotal:.2f} €")

    # 3. Tipo de cada variable
    print("Producto:", type(producto))
    print("Precio unitario:", type(precio_unitario))
    print("Unidades:", type(unidades))
    print("Es socio:", type(es_socio))
    print("Subtotal:", type(subtotal))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    Al multiplicar el precio unitario por 3 lo que se genera es un dato de tipo "float" ya que cuando multiplicamos un número float, el resultado se convierte autmáticamente en float. Si unidades fuese "3", python lanzaría un error de tipo "TypeError". Python no lo convierte por su cuenta ya que es de tipado fuerte.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 2 · Datos que llegan como texto

    *Nivel: básico · Capítulo 1.2*

    Un formulario web devuelve **todo como texto**, igual que `input()`. Estos son
    los datos de dos pedidos (no uses `input()` en marimo: los valores ya están
    escritos):

    | Variable | Significado |
    |---|---|
    | `cantidad_texto` | unidades pedidas |
    | `precio_texto` | precio unitario, en euros |
    | `descuento_a_texto` | descuento del pedido A, en %; **texto vacío** (`"\"`) si no hay |
    | `descuento_b_texto` | descuento del pedido B, en % |

    **Se pide:**

    1. Convierte `cantidad_texto` a `int` y `precio_texto` a `float`.
    2. Para cada descuento: si el texto está vacío, guarda `None`; si no, conviértelo
       a `float`. Hazlo con la forma `A if condición else B`.
    3. Calcula el importe final de cada pedido: `cantidad × precio` menos su
       descuento. Si el descuento es `None`, el porcentaje aplicado es `0`.
       Redondea con `round(valor, 2)` y muestra los dos importes.
    4. Comprueba con código: `int(float("7.5"))` y `bool("0")`.
       **No ejecutes** `int("7.5")` directamente, porque produce un error.

    Habrás repetido el cálculo para el pedido A y para el B. Más adelante, las
    funciones (capítulo 1.8) servirán para no repetir ese código.

    En «Tu respuesta»: ¿qué tipo de error produce `int("7.5")` y por qué? ¿Qué
    resultado esperabas para `int(float("7.5"))` y `bool("0")`, y coincide con lo
    que has visto? ¿Por qué se usa `None` y no `0` para «no hay descuento»?
    """)
    return


@app.cell
def _():
    # Datos del ejercicio (no los modifiques)
    cantidad_texto = "7"
    precio_texto = "19.95"
    descuento_a_texto = ""
    descuento_b_texto = "15"

    # 1. Conversión de cantidad y precio
    cantidad_texto = int(cantidad_texto)
    precio_texto = float(precio_texto)

    # 2. Descuentos: None si el texto está vacío
    descuento_a_texto = None if descuento_a_texto == "" else float(descuento_a_texto)

    descuento_b_texto = None if descuento_b_texto == "" else float(descuento_b_texto)

    # 3. Importe final de cada pedido
    importe = cantidad_texto * precio_texto

    pedido_a = round(importe - (0 if descuento_a_texto == None else importe * descuento_a_texto/100), 2)
    pedido_b = round(importe - (0 if descuento_b_texto == None else importe * descuento_b_texto/100), 2)

    print(pedido_a)
    print(pedido_b)

    # 4. Comprobaciones
    print(int(float("7.5")))
    print(bool("0"))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    Si ejecutas int("7.5"), python lanzará un error de tipo "ValueError" porque al pasar de un string a un int, python no reconoce el . como un carácter válido, por lo tanto lanza un error para detener la ejecución. Los resultados que me esperaba de las comprobaciones son los mismos que he visto, ya que cuando pasamos un float a int, python siempre va a redondear al número más pequeño. En el caso del bool, el resultado es True ya que "0" es una cadena de caracteres con contenido dentro. Se usa None para decir que no hay descuento porque así podemos distinguir entre la ausencia de un descuento y un descuento de valor cero.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Bloque 2 · Operadores y expresiones

    ## Ejercicio 3 · Predice y comprueba

    *Nivel: básico · Capítulo 1.3*

    En la celda de abajo hay ocho expresiones. **Antes de ejecutar la celda**,
    escribe en el comentario `# Predicción:` de cada una lo que crees que va a
    mostrar. Después ejecuta y compara.

    En «Tu respuesta» elige **dos expresiones** en las que tu predicción fallara o
    dudaras, y explica la regla de Python que determina el resultado. Si has
    acertado todas, explica la 4 y la 5 indicando el orden en que se evalúa cada
    operador.
    """)
    return


@app.cell
def _():
    # Escribe tu predicción en cada comentario ANTES de ejecutar.

    # 1. Predicción:
    # (5.0)
    print(10 / 2)

    # 2. Predicción:
    # (-4)
    print(-7 // 2)

    # 3. Predicción:
    # (2)
    print(-7 % 3)

    # 4. Predicción:
    # (50)
    print(2 + 3 * 4**2)

    # 5. Predicción:
    # (True)
    print(not 4 > 3 or 2 == 2)

    # 6. Predicción:
    # (False)
    print(0.1 + 0.2 == 0.3)

    # 7. Predicción:
    # (True)
    print(bool("False"))

    # 8. Predicción:
    # (True False)
    lista_a = [1, 2]
    lista_b = [1, 2]
    print(lista_a == lista_b, lista_a is lista_b)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    En la expresión 4, primero se evalúa la potencia, luego la multiplicación y finalmente se realiza la suma. En la expresión 5, primero se resuelve las comparaciones numéricas, después se aplica el operador lógico "not" que invierte el primer valor, y por último actúa el operador lógico "or".
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 4 · El cambio de la caja

    *Nivel: medio · Capítulo 1.3*

    El cliente paga un ticket con un billete y la caja debe devolver el cambio con
    la menor cantidad posible de billetes y monedas.

    **Se pide:**

    1. Calcula el cambio en euros (`entregado - total_ticket`) y exprésalo en
       **céntimos como entero** (`cambio_centimos`). Convertir a céntimos exige
       redondear: usa `round(...)`, no `int(...)`. Comprueba qué da `int(...)` y
       anótalo en la respuesta.
    2. Con `//` y `%` desglosa los céntimos en: billetes de 10 €, billetes de 5 €,
       monedas de 2 €, monedas de 1 € y **céntimos sueltos**. En cada paso, la
       cantidad de piezas es el cociente de dividir lo que queda entre el valor de
       la pieza, y lo que queda es el resto. Muestra una línea por tipo de pieza.
    3. Comprueba que la suma de todo lo devuelto, en céntimos, coincide con el
       cambio.

    En «Tu respuesta» explica: ¿por qué conviene trabajar con céntimos enteros en
    lugar de con euros decimales? Relaciona tu respuesta con lo que has visto en el
    ejercicio 3.

    **Ampliación (opcional).** Cuando hayas estudiado el capítulo 1.5, rehaz el
    apartado 2 con un `for` que recorra la lista `[1000, 500, 200, 100]`.
    """)
    return


@app.cell
def _():
    # Datos del ejercicio (no los modifiques)
    total_ticket = 37.85
    entregado = 50.00

    # 1. Cambio en céntimos (entero)
    cambio_centimos = round((entregado - total_ticket) * 100)

    # 2. Desglose con // y %
    billetes_10 = cambio_centimos // 1000
    cambio_centimos = cambio_centimos % 1000

    billetes_5 = cambio_centimos // 500
    cambio_centimos = cambio_centimos % 500

    moneda_2 = cambio_centimos // 200
    cambio_centimos = cambio_centimos % 200

    moneda_1 = cambio_centimos // 100
    cambio_centimos = cambio_centimos % 100
    # 3. Comprobación
    print(f"Billetes de 10€: {billetes_10}")
    print(f"Billetes de 5€: {billetes_5}")
    print(f"Monedas de 2€: {moneda_2}")
    print(f"Monedas de 1€: {moneda_1}")
    print(f"Céntimos sueltos: {cambio_centimos}")
    print(f"Suma total en céntimos: {(billetes_10 * 1000) + (billetes_5 * 500) + (moneda_2 * 200) + (moneda_1 * 100) + cambio_centimos}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    Si ponemos "int(entregado - total_ticket)", sale como resultado 12. Pienso que es más fácil trabajar con céntimos porque para modificar una variable, es mucho más cómodo y más claro trabajar con un número entero, en vez de con un número decimal. Además, que es más fácil poder gestionar el cambio de una compra así y podemos evitar problemas de precisión, ya que en el ejercicio 3, hacemos la operación 0.1 + 0.2 pero el resultado no es 0.3, por lo que si trabajamos con números enteros podemos evitar estos problemas de precisión.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 5 · Reglas de negocio con operadores lógicos

    *Nivel: medio · Capítulos 1.3 y 1.4*

    TechShop aplica estas reglas a cada cliente. En este ejercicio **no hace falta
    `if`**: cada regla es una expresión que produce `True` o `False`.

    | Variable a crear | Regla |
    |---|---|
    | `envio_gratis` | el total es de 60 € o más, **o** es socio |
    | `cupon_aplicable` | trae cupón (no es `None`) **y** el cupón está en la lista de `cupones_validos` |
    | `acceso_preventa` | es socio, **o** (lleva 24 meses o más **y** el total es de 80 € o más) |
    | `sin_ventajas` | no tiene envío gratis, ni cupón aplicable, ni acceso a la preventa |

    Aplica las cuatro reglas a cada uno de los tres clientes y muestra una línea
    por cliente con los cuatro resultados.

    **Después**, para el cliente A, calcula también `acceso_preventa_alt` con esta
    otra versión de la regla, y muestra los dos valores:
    `(es_socio or meses >= 24) and total >= 80`.

    En «Tu respuesta»: ¿por qué las dos versiones de `acceso_preventa` dan
    resultados distintos para el cliente A? ¿Por qué se comprueba la ausencia de
    cupón con `is None` y no con `== ''`?
    """)
    return


@app.cell
def _():
    # Datos del ejercicio (no los modifiques)
    cupones_validos = ["VIP10", "PRIMAVERA"]

    # Cliente A
    socio_a = True
    total_a = 42.50
    cupon_a = None
    meses_a = 4

    # Cliente B
    socio_b = False
    total_b = 55.00
    cupon_b = "VIP10"
    meses_b = 30

    # Cliente C
    socio_c = False
    total_c = 30.00
    cupon_c = "PROMO99"
    meses_c = 3

    # Reglas aplicadas a los tres clientes
    envio_gratis_a = total_a >= 60 or socio_a
    cupon_aplicable_a = cupon_a is not None and cupon_a in cupones_validos
    acceso_preventa_a = socio_a or meses_a >= 24 or total_a >= 80
    sin_ventajas_a = envio_gratis_a == False and cupon_aplicable_a == False and acceso_preventa_a == False

    print(f"Cliente A -> Envío gratis: {envio_gratis_a}, Cupón aplicable: {cupon_aplicable_a}, Acceso preventa: {acceso_preventa_a}, Sin ventajas: {sin_ventajas_a}")

    envio_gratis_b = total_b >= 60 or socio_b
    cupon_aplicable_b = cupon_b is not None and cupon_b in cupones_validos
    acceso_preventa_b = socio_b or meses_b >= 24 or total_b >= 80
    sin_ventajas_b = envio_gratis_b == False and cupon_aplicable_b == False and acceso_preventa_b == False

    print(f"Cliente B -> Envío gratis: {envio_gratis_b}, Cupón aplicable: {cupon_aplicable_b}, Acceso preventa: {acceso_preventa_b}, Sin ventajas: {sin_ventajas_b}")

    envio_gratis_c = total_c >= 60 or socio_c
    cupon_aplicable_c = cupon_c is not None and cupon_c in cupones_validos
    acceso_preventa_c = socio_c or meses_c >= 24 or total_c >= 80
    sin_ventajas_c = envio_gratis_c == False and cupon_aplicable_c == False and acceso_preventa_c == False

    print(f"Cliente C -> Envío gratis: {envio_gratis_c}, Cupón aplicable: {cupon_aplicable_c}, Acceso preventa: {acceso_preventa_c}, Sin ventajas: {sin_ventajas_c}")

    # Versión alternativa de la preventa (cliente A)
    acceso_preventa_alt = (socio_a or meses_a >= 24) and total_a >= 80

    print(f"Cliente A alternativo -> Envío gratis: {envio_gratis_a}, Cupón aplicable: {cupon_aplicable_a}, Acceso preventa: {acceso_preventa_alt}, Sin ventajas: {sin_ventajas_a}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    En el acceso preventa de A es difente al de A alternativo porque la regla que determina el bool es diferente. En la de A, la regla es si todas las ventajas anteriores eran falsas, en cambio, en la de A alternativo, la regla es si es socio o tiene más de 24 meses, y el total es igual o superior a 80€. En el caso del cupón, se usa is None ya que así podemos asegurar que esa variable no tiene ningún tipo de dato almacenado, ya que si tuviera "\", se podría considerar como que en el futuro tenga un valor.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Bloque 3 · Condicionales

    ## Ejercicio 6 · Tarifa de envío

    *Nivel: medio · Capítulo 1.4*

    TechShop calcula el coste de envío de un paquete con estas reglas:

    | Peso del paquete | Coste base |
    |---|---|
    | 0 kg o menos | peso no válido |
    | hasta 1 kg (incluido) | 3,95 € |
    | más de 1 kg y hasta 5 kg (incluido) | 5,95 € |
    | más de 5 kg y hasta 20 kg (incluido) | 9,95 € |
    | más de 20 kg | no se admite |

    - Si el destino **no** es la península, se suman 6,00 € de recargo.
    - Si el destino es la península y el total del pedido es de 60 € o más, el envío
      es **gratis** (coste 0 €).

    **Se pide:** escribe el programa con `if`/`elif`/`else` (puedes anidar). Debe
    guardar el resultado en una variable y mostrarlo con uno de estos formatos:
    `Coste de envío: <importe> €`, `Peso no válido` o
    `No admitido: supera los 20 kg`.

    **Prueba tu programa** con los seis casos de la tabla de «Tu respuesta»,
    cambiando `peso_kg`, `destino` y `total_pedido` en la celda de datos. Anota
    el resultado de cada caso en la tabla. Al entregar, deja en la celda los datos
    del caso A.

    Además, responde: ¿qué ocurriría si pusieras la rama `peso_kg <= 5` **antes**
    que la de `peso_kg <= 1`? ¿Qué casos de la tabla son «límites» y por qué
    importa probarlos?
    """)
    return


@app.cell
def _():
    # Datos del ejercicio: caso A (cámbialos para probar los demás casos)
    peso_kg = 5
    destino = "peninsula"  # "peninsula", "baleares" o "canarias"
    total_pedido = 25.0

    # Tu programa
    if peso_kg <= 0:
        importe_pedido = -1

    elif peso_kg <= 1:
        importe_pedido = 3.95

    elif peso_kg > 1 and peso_kg <= 5:
        importe_pedido = 5.95

    elif peso_kg > 5 and peso_kg <= 20:
        importe_pedido = 9.95

    elif peso_kg > 20:
        importe_pedido = -1

    if importe_pedido >= 0:
        if destino != "peninsula":
            importe_pedido += 6

        if destino == "peninsula" and total_pedido >= 60:
            print("El envío es gratis")

        else:
            print(f"Coste de envío: {importe_pedido} €")

    else:
        if peso_kg <= 0:
            print("Peso no válido")

        else:
            print("No admitido: supera los 20 kg")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    | Caso | Peso | Destino | Total pedido | Resultado |
    |---|---|---|---|---|
    | A | 5 kg | península | 25,00 € | 5.95 € |
    | B | 5,01 kg | canarias | 40,00 € | 15.95 € |
    | C | 3 kg | baleares | 75,00 € | 11.95 € |
    | D | 2 kg | península | 60,00 € | Gratis |
    | E | 20,5 kg | península | 100,00 € | No admitido: supera los 20kg |
    | F | 0 kg | península | 30,00 € | Peso no válido |

    Si colocaras la condición peso_kg <= 5 antes que la de peso_kg <= 1 en la estructura if-elif, se produciría un error lógico debido al orden de evaluación. Los valores límites son 0, 1, 5 y 20, es importante probarlo para garantizar que un peso caiga justo en el rango que debería de estar y reciba el importe de envío adecuado.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 7 · Validar un pedido

    *Nivel: medio · Capítulo 1.4*

    Antes de confirmar un pedido hay que validarlo. Se comprueban **cuatro cosas**,
    en este orden:

    1. La dirección no puede estar vacía. Una dirección con solo espacios también
       cuenta como vacía (usa `.strip()`).
    2. Las unidades deben ser mayores que cero.
    3. Las unidades no pueden superar el `stock_disponible`.
    4. El pago debe estar confirmado.

    **Se pide:**

    - **a)** Escribe una cadena `if`/`elif`/`else` que guarde en `aviso` el
      **primer** problema encontrado, o `"Pedido aceptado"` si no hay ninguno.
      Muestra `aviso`.
    - **b)** Reescríbelo con `if` **independientes**, para mostrar **todos** los
      problemas (uno por línea) y, al final, cuántos hay. Si no hay ninguno,
      muestra `Pedido aceptado`.
    - **c)** Con un ternario, guarda en `palabra` el texto `"unidad"` si hay una
      unidad y `"unidades"` en otro caso, y muestra `Pedido de <n> <palabra>`.

    En «Tu respuesta»: ¿por qué el apartado a) y el b) no muestran lo mismo con
    estos datos? ¿En qué situación elegirías cada uno?
    """)
    return


@app.cell
def _():
    # Datos del ejercicio (no los modifiques)
    direccion = "   "
    unidades_pedido = 15
    stock_disponible = 12
    pago_confirmado = False

    # a) Solo el primer problema
    if direccion.strip() == "":
        aviso = "La dirección no puede estar vacía"

    elif unidades_pedido <= 0:
        aviso = "Las unidades deben ser mayor que 0"

    elif unidades_pedido > stock_disponible:
        aviso = "Las unidades no pueden superar el stock disponible"

    elif pago_confirmado == False:
        aviso = "El pago debe de estar confirmado"
    else:
        aviso = "Pedido aceptado"

    print(aviso)

    # b) Todos los problemas

    problemas = 0

    if direccion.strip() == "":
        problemas += 1

    if unidades_pedido <= 0:
        problemas += 1

    if unidades_pedido > stock_disponible:
        problemas += 1

    if pago_confirmado == False:
        problemas += 1

    if problemas > 0:
        print(f"Hay {problemas} problemas encontrados")

    else:
        print("Pedido aceptado")

    # c) Singular o plural
    palabra = "unidades" if unidades_pedido > 1 else "unidad"
    print(f"Pedido de {unidades_pedido} {palabra}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    No muestran el mismo resultado porque en el primer bloque lo que se busca es que el sistema muestre únicamente el primer problema que encuente, por otro lado, en el segundo bloque, lo que se busca es que el sistema diga la cantidad de errores que ha encontrado. Yo elegiría la primera opción si lo que busco es solucionar los problemas uno a uno, pero en el caso que quiera saber cuantos errores hay, escogería la opción dos.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    # Bloque 4 · Bucles

    ## Ejercicio 8 · El cierre de caja

    *Nivel: medio · Capítulo 1.5*

    La caja registra los importes del día en una lista, en el orden en que ocurren:

    - un importe **positivo** es una venta;
    - un importe **negativo** es una devolución (no cuenta como venta);
    - un importe **igual a 0** indica el **cierre de caja**: lo que haya después
      pertenece a otra jornada y no debe procesarse.

    **Se pide:** con **un único bucle** `for` calcula y muestra:

    1. número de ventas y total de ventas;
    2. total devuelto (en positivo);
    3. neto de caja (ventas menos devoluciones);
    4. ticket medio (total de ventas entre número de ventas) y la venta más alta.

    Si no hay ninguna venta, el ticket medio no se puede calcular: muestra
    `Sin ventas` en lugar de dividir entre cero. Para la venta más alta, no
    inicies la variable en `0` ni en un valor inventado: justifica tu elección.

    En «Tu respuesta»: ¿para qué sirven aquí `break` y `continue`? Sustituye el
    `break` por `continue`, ejecuta y anota cuánto cambia el total de ventas y por
    qué. Deja el `break` al entregar.
    """)
    return


@app.cell
def _():
    # Datos del ejercicio (no los modifiques)
    importes_dia = [24.90, 59.00, -15.00, 120.50, 8.75, -8.75, 310.00, 0, 45.00, 19.90]

    # Tu programa

    ventas = 0
    total_ventas = 0
    neto_caja = 0
    venta_mas_alta = None

    for importe_caja in importes_dia:

        # Si el importe es 0 cerramos la caja y dejamos de recibir importes
        if importe_caja == 0:
            break

        if importe_caja > 0:
            ventas += 1
            total_ventas += importe_caja

        neto_caja += importe_caja

        if venta_mas_alta == None:
            venta_mas_alta = importe_caja

        else:
            venta_mas_alta  = importe_caja if importe_caja > venta_mas_alta else venta_mas_alta


    ticket_medio = total_ventas / ventas

    print(f"Número de ventas: {ventas}")
    print(f"Total de ventas: {total_ventas} €")
    print(f"Neto de caja: {neto_caja} €")
    print(f"Ticket medio: {ticket_medio} €")
    print(f"Venta más alta: {venta_mas_alta} €")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    Para inicializar la variable de "venta_mas_alta" he decidido asignarle None ya que así podemos decir que esa variable no tiene ningún tipo de dato dentro. Break sirve para salir del bucle, por ejemplo, en mi ejercicio lo uso para salir del bucle cuando encuntra un importe de 0€. El continue sirve para seguir con el bucle y no se saldría, como si haría el break. Si usamos continue en vez de break en este ejercicio, el resultado sería que las ventas que encontramos después del 0 (que serían de otro día) también se sumarían a las ventas de hoy. En el resultado cambia lo siguiente:

    Break:
    Número de ventas: 5
    Total de ventas: 523.15 €
    Neto de caja: 499.4 €
    Ticket medio: 104.63 €
    Venta más alta: 310.0 €

    Continue:
    Número de ventas: 7
    Total de ventas: 588.05 €
    Neto de caja: 564.3 €
    Ticket medio: 84.00714285714285 €
    Venta más alta: 310.0 €
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 9 · ¿Cuánto aguanta el stock?

    *Nivel: medio · Capítulo 1.5*

    Un artículo tiene `existencias_iniciales` unidades. El primer día se venden
    `venta_primer_dia` unidades, y cada día se vende `aumento_diario` más que el
    anterior. Hay que hacer un pedido al proveedor en cuanto las existencias
    **bajen del punto de reposición o lleguen a él** (es decir, cuando dejen de
    ser mayores que `punto_reposicion`).

    **Se pide:** con un `while`, simula los días y, en cada vuelta, muestra
    `Día <n>: venta <v> → existencias <e>`. Al terminar, muestra el día en que
    se llega al punto de reposición y cuántas unidades quedan.

    **Antes de ejecutar**, haz a mano la tabla de traza de las **tres primeras
    vueltas** (en «Tu respuesta») y compárala con la salida del programa.

    En «Tu respuesta» responde además:

    - ¿Qué comprueba el `while` al empezar cada vuelta? ¿Por qué es necesaria una
      vuelta más cuando las existencias valen 104 y el punto es 100?
    - ¿Qué línea de tu bucle, si la borras, lo convierte en infinito?
    - ¿Por qué aquí es más natural un `while` que un `for`?
    """)
    return


@app.cell
def _():
    # Datos del ejercicio (no los modifiques)
    existencias_iniciales = 400
    venta_primer_dia = 30
    aumento_diario = 2
    punto_reposicion = 100

    # Tu programa

    dia = 0

    while existencias_iniciales > punto_reposicion:

        dia += 1

        existencias_iniciales -= venta_primer_dia

        print(f"Día {dia}: venta {venta_primer_dia} -> existencias {existencias_iniciales}")

        if existencias_iniciales < punto_reposicion:
            print(f"El día {dia} es el día de reposición, quedan {existencias_iniciales} existencias")

        venta_primer_dia += aumento_diario
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    Tabla de traza (tres primeras vueltas):

    | Día | Venta del día | Existencias al final del día |
    |---|---|---|
    | 1 | 30 | 370 |
    | 2 | 32 | 338 |
    | 3 | 34 | 304 |

    El while comprueba que las existencias iniciales son mayores que el punto de reposición. Es necesaria una vuelta más cuando las existencias son 104 porque el sistema deja de vender cuando las existencias son menores de 100, por lo tanto, al ser 104, el programa sigue haciendo la venta. Sería un bucle infinito si borro la línea de "existencias_iniciales -= venta_primer_dia" ya que en esta línea es donde restamos las ventas de las existencias, si borro esta línea, no se restarían y por lo tanto el bucle no pararía nunca. Es más natural un while que un for porque el while da vueltas hasta que se cumpla la condición que se le ha indicado, en cambio, un bucle for da unas vueltas indicadas, y no hasta que se cumpla una condición.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Ejercicio 10 · El simulador de caja (ejercicio integrador)

    *Nivel: integrador · Capítulos 1.2 a 1.5*

    La caja procesa una lista de **órdenes** de texto, una detrás de otra. Cada
    producto cuesta `precio_producto` euros. Las órdenes son:

    | Orden | Efecto |
    |---|---|
    | `producto` | suma una unidad a los artículos y su precio al total |
    | `descuento` | aplica un 10 % de descuento **al total acumulado en ese momento**, pero **solo una vez**. Si ya se aplicó, muestra `El descuento ya está aplicado` |
    | `cobrar` | muestra `Ticket: <n> artículos → <total> €` y **termina** (las órdenes siguientes no se procesan) |
    | cualquier otra | muestra `Orden desconocida: <orden>` y continúa |

    El teclado de la caja es poco fiable: la misma orden puede llegar con
    mayúsculas o con espacios alrededor, y debe tratarse igual (`"Producto"`,
    `"PRODUCTO "` y `"producto"` son la misma orden). En `Orden desconocida` muestra
    la orden **tal como llegó**.

    **Se pide:** programa el simulador con un `for` sobre `ordenes`, las
    variables auxiliares que necesites (un contador, un acumulador y una
    variable que recuerde si el descuento ya se aplicó) y `if`/`elif`/`else`.

    En «Tu respuesta»: ¿qué variable hace de «interruptor» y por qué es necesaria?
    ¿Qué cambiaría si no pusieras `break` en la orden `cobrar`? Concreta el
    efecto con estos datos.

    **Ampliación (opcional).** Reescribe la cadena `if`/`elif` con `match`/`case`
    (capítulo 1.4) y explica en una frase qué ventaja y qué límite tiene.
    """)
    return


@app.cell
def _():
    # Datos del ejercicio (no los modifiques)
    ordenes = ["producto", "Producto", "descuento", "producto", "DESCUENTO", "devolver", "cobrar", "producto"]
    precio_producto = 12.50

    # Tu programa

    articulos = 0
    total_articulos = 0
    cupon_aplicado = False

    for orden in ordenes:

        if orden.strip().lower() == "producto":
            articulos += 1
            total_articulos += precio_producto

        # Comprobamos que el descuento no se ha aplicado anteriormente, y que solo se pueda aplicar una única vez 
        elif orden.strip().lower() == "descuento":
            if cupon_aplicado == False:
                total_articulos -= (total_articulos * 0.10)
                cupon_aplicado = True
            else:
                print("El descuento ya está aplicado")

        elif orden.strip().lower() == "cobrar":
            print(f"Ticket: {articulos} artículos -> {total_articulos} €")
            break

        else:
            print(f"Orden desconocida: {orden}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tu respuesta**

    La variable interruptor sería la variable de "cupon_aplicado", esta variable está desactivada (False), en el caso de que haya un cupón, la variable se activa (True) e impide que el sistema vuelva a aplicar otro descuento. Si no pusieramos break cuando la orden es "cobrar", el sistema seguiría añadiendo productos al total ya que el bucle no pararía, además no mostraría el ticket final, únicamente mostraría el ticket que había antes de llegar a "cobrar".
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## Antes de entregar

    - [ ] He rellenado `alumno` al principio.
    - [ ] No queda ninguna celda con error.
    - [ ] He dejado los datos originales de cada ejercicio (ejercicios 6 y 8).
    - [ ] He escrito la respuesta en las celdas «Tu respuesta» donde se pide.
    - [ ] Mi código tiene comentarios donde la lógica no es evidente.
    """)
    return


if __name__ == "__main__":
    app.run()
