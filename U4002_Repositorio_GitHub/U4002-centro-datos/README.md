# Unit 4002 — Engineering Mathematics

**Jorge Mallo** · Profesor: Ángel Manuel García Carmona · Curso 2026–2027

Estudio matemático de un centro de datos hipotético de 100 servidores de 500 W, potencia IT nominal de 50 kW y PUE supuesto de 1,30. Se integran modelos energéticos, estadística, probabilidad, señales y vectores. No hay mediciones reales.

## Documentos y navegación

| Evidencia | Contenido | Comprobaciones |
|---|---|---:|
| [Paper científico integrado](paper/U4002_Paper_LO1_LO2_LO3_Jorge_Mallo.pdf) | LO1–LO3 en una investigación; [Word editable](paper/U4002_Paper_LO1_LO2_LO3_Jorge_Mallo.docx) | — |
| [LO1](LO1/) | Energía, crecimiento y enfriamiento | 14 |
| [LO2](LO2/) | Dataset, estadística, probabilidad, contraste y auditoría de IA | 13 |
| [LO3](LO3/) | Ondas, vectores, hiperbólicas y experimentación | 26 |
| [Presentación definitiva](LO3/presentacion/LO3_Presentacion_Defensa_Simplificada.pdf) | Siete diapositivas para la defensa (5–6 minutos) | — |
| [Trazabilidad](DOCUMENTACION.md) | Evidencias por criterio, supuestos y limitaciones | — |

Cada carpeta LO incluye el documento aportado, notebook, parámetros, PNG y CSV de resultados. El LO2 incluye además el dataset. Los CSV de parámetros son fichas descriptivas: los valores operativos de cada simulación están definidos en sus notebooks.

## Ejecutar

Con Python instalado, desde la raíz:

```bash
python -m pip install -r requirements.txt
python scripts/reproducir.py
```

Para ejecutar una sola parte: `python scripts/reproducir.py --lo LO2` (también LO1 o LO3). Para actualizar las salidas embebidas de los cuadernos: añadir `--actualizar-notebook`. Se regeneran las figuras PNG y los CSV por LO; el script ejecuta Python directamente, sin necesidad de un kernel de Jupyter.

Para uso interactivo: `python -m pip install jupyterlab`, luego `python -m jupyterlab`; abrir cada IPYNB desde su carpeta y ejecutar todas las celdas. Se necesita el CSV LO2 en la estructura incluida. Los notebooks contienen resultados visibles de las ejecuciones.

## Uso y alcance

Todos los escenarios son hipotéticos. OK significa error dentro de tolerancia, no una calificación ni una validación de la realidad física. ChatGPT se utilizó para cálculos, búsqueda y programación; Claude para estructura y la presentación inicial; ChatGPT para simplificar la presentación final. El alumno debe comprender y reproducir los procedimientos. El LO1 original se mantiene sin corregir a petición del estudiante. El paper integrado reorganiza la estructura y preserva los resultados de partida. LO4 queda pendiente.

Consulta [SUBIR_A_GITHUB.md](SUBIR_A_GITHUB.md) para publicar y obtener el enlace y commit de entrega.
