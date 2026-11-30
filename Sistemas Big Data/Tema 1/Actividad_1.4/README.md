# Actividad 1.4 – Extracción de datos estructurados con OpenCV y PyTesseract (OCR)

Proyecto académico de **Sistemas de Big Data** que transforma datos no estructurados (la imagen de la línea temporal de ascenso del **Apollo 11**) en un conjunto de datos estructurado en formato **CSV** (`Documento_apollo11.csv`) mediante preprocesamiento de imágenes con **OpenCV** y reconocimiento óptico de caracteres (**OCR**) con **PyTesseract**.

---

## Características Principales (Features)

- **Segmentación por regiones de interés (ROI):** recorta la imagen original (`1571 × 1196 px`) mediante *slicing* de matrices en seis bloques independientes (cabecera `FLIGHT PLAN`, columnas `TIME`, `EVENT` y `REMARKS`, pie de tabla en cuatro casillas individuales y subpie inferior) para evitar que el OCR mezcle datos entre columnas o lea las líneas negras del borde.
- **Preprocesamiento de imagen con OpenCV:** aplica reescalado con interpolación bicúbica (`INTER_CUBIC`, factor `×2` en general y `×3` en el subpie por su tipografía reducida) y binarización por umbral (`THRESH_BINARY`, umbral `127`) para maximizar la legibilidad.
- **Reconocimiento OCR adaptable por zona:** combina distintos modos de segmentación de página de Tesseract según la geometría de cada bloque (`--psm 7` para líneas únicas en cabecera y casillas del pie, `--psm 6` para bloques uniformes en `TIME` y `EVENT`, y `--psm 4` para columnas con bloques separados en `REMARKS` y subpie).
- **Limpieza y normalización con expresiones regulares:** elimina guiones residuales (`"- "`), agrupa eventos multilínea mediante patrones `re`, divide las observaciones de `REMARKS` y corrige confusiones de caracteres del OCR (`j` → `i` en `PAGE 3-i`).
- **Estructuración tabular completa y exportación a CSV:** construye un `DataFrame` de **Pandas** de 3 columnas con la cabecera centrada en la parte superior, los encabezados y registros alineados (mapeando `REMARKS` en sus índices exactos `0, 6, 7 y 9`), el pie repartido en 3 columnas y el subpie inferior, exportando el resultado a `Documento_apollo11.csv`.
- **Rutas portables y control de errores:** localiza automáticamente la imagen junto al script mediante `pathlib.Path` y valida la carga correcta antes de ejecutar el pipeline.

---

## Tecnologías Utilizadas

- **Lenguaje:** Python 3
- **Procesamiento de imágenes:** [OpenCV (`opencv-python`)](https://opencv.org/) y [Pillow (`pillow`)](https://python-pillow.org/)
- **Reconocimiento Óptico de Caracteres (OCR):** [PyTesseract (`pytesseract`)](https://pypi.org/project/pytesseract/) y [Tesseract OCR](https://github.com/tesseract-ocr/tesseract)
- **Manipulación y exportación de datos:** [Pandas (`pandas`)](https://pandas.pydata.org/)
- **Visualización y depuración de recortes:** [Matplotlib (`matplotlib`)](https://matplotlib.org/)
- **Procesamiento de texto y rutas:** Módulos estándar `re` y `pathlib`
- **Gestión de entorno y dependencias:** `uv` / `pip`

---

## Requisitos Previos

Antes de ejecutar el proyecto, asegúrate de contar con las siguientes herramientas instaladas:

- **Python:** versión `3.10` o superior (probado en Python `3.14`).
- **Git:** para clonar el repositorio y gestionar versiones.
- **Tesseract OCR (motor del sistema):**
  - **Windows:** instalador oficial de [UB-Mannheim Tesseract](https://github.com/UB-Mannheim/tesseract/wiki) (ruta por defecto: `C:\Program Files\Tesseract-OCR\tesseract.exe`).
  - **macOS:** `brew install tesseract`
  - **Linux (Debian/Ubuntu):** `sudo apt update && sudo apt install tesseract-ocr`
- **Gestor de paquetes:** [`uv`](https://docs.astral.sh/uv/) (recomendado) o `pip`.

---

## Instalación y Configuración

### 1. Clonar el repositorio

```bash
git clone https://github.com/Antoniolp03/Especializacion.git
cd "Especializacion/Sistemas Big Data/Tema 1/Actividad_1.4"
```

### 2. Crear el entorno virtual e instalar dependencias

**Opción A – Con `uv` (recomendado):**

```bash
uv sync
```

**Opción B – Con `venv` y `pip`:**

```bash
python -m venv .venv

# Activar en Windows (PowerShell)
.\.venv\Scripts\Activate.ps1

# Activar en Linux / macOS
source .venv/bin/activate

# Instalar dependencias
pip install opencv-python pytesseract pillow pandas matplotlib
```

### 3. Configurar Tesseract OCR

- En **Windows**, si instalaste Tesseract en la ruta por defecto, el script ya la configura automáticamente mediante `setattr` (utilizado para evitar avisos de tipado estático en VS Code):
  ```python
  setattr(pytesseract.pytesseract, "tesseract_cmd", r"C:\Program Files\Tesseract-OCR\tesseract.exe")
  ```
- En **Linux / macOS**, si `tesseract` está disponible en el `PATH` del sistema, puedes comentar esa línea o indicar `/usr/bin/tesseract`.
- La imagen `apollo 11 ascent timeline.webp` se resuelve de forma automática en la misma carpeta que `main.py` gracias a `Path(__file__).parent`, por lo que no hace falta modificar rutas locales.

---

## Guía de Uso

### Ejecución del script principal

Con `uv`:

```bash
uv run python main.py
```

Con el entorno virtual activado:

```bash
python main.py
```

Al finalizar, se generará el archivo `Documento_apollo11.csv` en el directorio de trabajo con toda la estructura del documento.

### Detalle de los recortes y parámetros OCR aplicados

| Sección | Coordenadas (`img[y1:y2, x1:x2]`) | Escala | Configuración OCR | Limpieza y estructuración aplicada |
| :--- | :--- | :---: | :---: | :--- |
| **Cabecera (`FLIGHT PLAN`)** | `img[140:195, 550:950]` | `×2` | `--psm 7` | Normalización de espacios y colocación centrada en la primera fila del CSV. |
| **Columna 1 (`TIME`)** | `img[200:1090, 50:270]` | `×2` | `--psm 6` | Eliminación de guiones iniciales (`"- "`) y separación por registros. |
| **Columna 2 (`EVENT`)** | `img[200:1090, 270:800]` | `×2` | `--psm 6` | Unificación de saltos de línea y extracción mediante regex (`EVENT`, prefijos `XX:`–`XXXX:` y `MAX Q`). |
| **Columna 3 (`REMARKS`)** | `img[200:1090, 900:]` | `×2` | `--psm 4` | División por bloques mediante regex (dobles saltos de línea o prefijos `ALTITUDE` / `PROP DUMP`) y asignación a los índices `0, 6, 7 y 9`. |
| **Pie de tabla (4 casillas)** | `img[1094:1129, 125:430]`<br>`img[1094:1129, 440:810]`<br>`img[1094:1129, 822:1210]`<br>`img[1094:1129, 1220:1400]` | `×2` | `--psm 7` | Recorte individual sin bordes, corrección de `j` por `i` en `PAGE 3-i` y reparto en 3 columnas (`MISSON G` \| `EDITION FINAL \| DATE JULY 1, 1969` \| `PAGE 3-i`). |
| **Subpie (`MSC FORM 2114C`)** | `img[1137:1168, 120:380]` | `×3` | `--psm 4` | Reescalado ampliado para tipografía pequeña, normalización de espacios y colocación en la fila final. |

### Ejemplo práctico de uso e inspección visual

Puedes invocar la función principal sobre otra ruta o comprobar visualmente cualquier recorte binarizado con `matplotlib`:

```python
import cv2
from matplotlib import pyplot as plt
from main import imagen_a_texto

# Ejecutar el pipeline completo sobre la imagen del Apollo 11
imagen_a_texto("apollo 11 ascent timeline.webp")

# Inspección visual de un recorte preprocesado
img = cv2.imread("apollo 11 ascent timeline.webp")
recorte = img[200:1090, 50:270]
recorte = cv2.resize(recorte, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
_, binarizado = cv2.threshold(recorte, 127, 255, cv2.THRESH_BINARY)

plt.imshow(binarizado, cmap="gray")
plt.title("Imagen preprocesada (Columna TIME)")
plt.axis("off")
plt.show()
```

---

## Pruebas (Testing)

La validación del proyecto se realiza comprobando el motor OCR y verificando el archivo estructurado generado tras la ejecución:

1. **Comprobar que Tesseract OCR responde correctamente en el sistema:**
   ```bash
   tesseract --version
   ```
2. **Validar la ejecución completa del pipeline (prueba de integración manual):**
   ```bash
   uv run python main.py
   ```
   Verifica que el script termina sin mensajes de error de carga ni excepciones de `TesseractNotFoundError`, y que el archivo `Documento_apollo11.csv` contiene:
   - La cabecera `FLIGHT PLAN` en la primera fila.
   - Los títulos `TIME`, `EVENT` y `REMARKS` seguidos de todos los hitos alineados.
   - El pie de tabla repartido en 3 columnas y el código `MSC FORM 2114C (JUL 67)` en la última fila.
3. **Ejecución de pruebas automatizadas (si se añaden tests unitarios con `pytest` en `tests/`):**
   ```bash
   uv run pytest -v
   ```

---

## Estructura del Proyecto

```text
Actividad_1.4/
├── apollo 11 ascent timeline.webp   # Imagen original del plan de ascenso (1571 x 1196 px)
├── main.py                          # Script principal: carga, recorte, preprocesado, OCR y exportación
├── Documento_apollo11.csv           # Conjunto de datos estructurado generado en formato CSV
├── pyproject.toml                   # Configuración del proyecto y dependencias (uv)
├── uv.lock                          # Archivo de bloqueo de versiones de dependencias
├── .gitignore                       # Exclusión de .venv/, __pycache__/ y temporales
├── LICENSE                          # Licencia del proyecto (MIT)
└── README.md                        # Documentación principal del repositorio
```

---

## Problemas Encontrados y Soluciones

- **Mezcla de texto entre columnas:** ejecutar OCR sobre la imagen completa desordenaba la correspondencia entre tiempos y eventos. Se resolvió segmentando la imagen en recortes independientes por coordenadas.
- **Ruido por bordes negros en el pie de tabla:** al recortar todo el pie de golpe, las líneas divisorias generaban símbolos extraños en Tesseract. Se solucionó recortando cada una de las 4 casillas por dentro de los márgenes con `--psm 7`.
- **Errores en tipografía pequeña:** el tamaño original producía fallos de reconocimiento; el reescalado `×2` (y `×3` en el subpie) con interpolación bicúbica y binarización mejoró la precisión.
- **Confusión de caracteres y filas vacías en `REMARKS`:** se corrigió la lectura de `j` por `i` en `PAGE 3-i` y se asignó cada bloque de `REMARKS` a su fila exacta del `DataFrame` mediante `df.loc`.

---

## Cómo Contribuir (Contributing)

Las contribuciones para mejorar la precisión del OCR, automatizar la detección de columnas o ampliar la cobertura de pruebas son bienvenidas:

1. Haz un **Fork** del repositorio.
2. Crea una rama descriptiva para tu mejora:
   ```bash
   git checkout -b feat/mejora-preprocesado
   ```
3. Realiza **commits pequeños y claros** (evitando *monster commits*):
   ```bash
   git commit -m "feat: añadir detección automática de columnas"
   ```
4. Sube tu rama al repositorio remoto:
   ```bash
   git push origin feat/mejora-preprocesado
   ```
5. Abre un **Pull Request** explicando los cambios propuestos.

---

## Autores y Agradecimientos

- **Autor:** `Antonio López Pina` – Alumno del Curso de Especialización en Inteligencia Artificial y Big Data (asignatura *Sistemas de Big Data*).
- **Recursos y agradecimientos:**
  - Documentación de [OpenCV](https://docs.opencv.org/) y [PyTesseract](https://pypi.org/project/pytesseract/).
  - Instaladores de Tesseract para Windows mantenidos por [UB-Mannheim](https://github.com/UB-Mannheim/tesseract/wiki).
  - Tutorial de recorte y transformaciones con OpenCV de [OMES](https://omes-va.com/trasladar-rotar-escalar-recortar-una-imagen-opencv/).
  - Documentación histórica del plan de vuelo del **Apollo 11**.

---

## Licencia

Este proyecto se distribuye bajo la licencia **MIT**. Consulta el archivo [`LICENSE`](./LICENSE) para más detalles.