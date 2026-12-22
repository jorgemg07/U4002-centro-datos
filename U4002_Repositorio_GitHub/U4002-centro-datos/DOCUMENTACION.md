# Documentación y trazabilidad del proyecto

## Objetivo
Estudiar el consumo y refrigeración de un centro de datos hipotético y valorar cómo interpretar sus señales y datos mediante matemáticas y herramientas computacionales.

## Mapa de evidencias
| Criterio | Sección del paper integrado | Evidencia |
|---|---|---|
| P1 | 3.1–3.3 | LO1 notebook: potencia, unidades y energía |
| P2 | 3.4 | LO1 notebook: progresiones y consumo proyectado |
| P3 | 3.5 | LO1 notebook: curva y tiempo de refrigeración |
| M1 | 3.6 | Justificación y límites de métodos |
| D1 | 3.7, 4.5, 6 | Traducción a decisiones, gráficas y funciones reproducibles |
| P4 | 4.1–4.2 | LO2 CSV, descriptiva, correlación y regresión |
| P5 | 4.3 | Binomial, Poisson y normal |
| M2 | 4.4 | Contraste binomial unilateral |
| P6 | 5.1 | Sinusoide, amplitud, frecuencia, fase, periodo e identidades |
| P7 | 5.3 | Componentes, módulo, dirección y vectores 2D/3D |
| M3 | 5.2 | Suma de ondas por identidades de ángulos compuestos |
| D2 | 5.1–5.5 | Cuatro problemas, comparación analítica-numérica y variación de parámetros |

No se garantiza una calificación por este mapa; sirve para localizar evidencias.

## Datos
- LO1: hipótesis nominales y evolución teórica, constantes en los modelos.
- LO2: 30 escenarios independientes simulados; semilla 4002, CPU en %, potencia IT en kW y aire en °C; los datos no son temporales ni medidos. Los rangos, valores finitos y duplicados se validan en el notebook.
- LO3: una señal periódica ideal, vibración de dos fuentes a 50 Hz, geometría de dos chorros y sensores e intercambio térmico en una aleta ideal. Los datos no proceden del LO2 cronológicamente.
- El PUE se supone constante, y los umbrales son didácticos, no límites de seguridad.

## Verificación y versiones
El script ejecuta los tres notebooks y conserva transcripciones y CSV; 14 + 13 + 26 = 53 comprobaciones registradas. El LO1 complementario fue preparado después de su entrega. La presentación definitiva LO3 de siete diapositivas utiliza las 26 comprobaciones y los métodos efectivamente implementados en el notebook. Incluye referencias a las secciones del paper y problemas del notebook. Las presentaciones anteriores se retiraron de la carpeta de entrega. Los Word originales se conservan; el integrado adapta títulos, figuras y tablas a una sola numeración, no modifica los cálculos de LO1. Las observaciones del profesor sobre LO1 quedan pendientes a petición del estudiante.

Antes de la defensa: reproducir el código, entender cada fórmula, revisar las hipótesis, subir el repositorio y entregar el enlace y el commit identificable en el espacio del profesor.
