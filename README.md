# Sensibilidad del aporte vial de MP10 y MP2,5 a perturbaciones meteorológicas en terreno cordillerano

**Caso Los Bronces Integrado · Edición verificada del 13 de diciembre de 2026**

[Leer la tesis en PDF](tesis/Tesis_2026-12-13.pdf) · [Descargar las fuentes LaTeX y figuras](tesis/Fuentes_LaTeX_2026-12-13.zip) · [Ver el método](METODO.md)

La tesis estudia cómo cambian las concentraciones aportadas por 873 arcos viales al variar la temperatura y la rapidez del viento. La cadena WRF–MMIF–AERMET–AERMOD mantiene las emisiones fijas. El análisis se centra en cuatro de los 40 receptores del panel. Estos corresponden a Los Bronces, Piedra Carvajal, Sulfatos y La Paloma.

## Diseño y resultados

| Análisis | Configuraciones | Casos diarios |
|---|---|---:|
| Capítulo de resultados | BASE, cuatro ajustes individuales de ±1 desviación estándar de temperatura o rapidez y cuatro combinaciones. La rapidez mínima es cero y se conserva la dirección | 3276 |
| Ensayo complementario del anexo J | Tres variantes que invierten el sentido del viento cuando la resta de rapidez cruza cero. El sufijo del archivo es _INV | 1092 |

Los 4368 casos cubren dos fracciones y 182 fechas de ejecución. La comparación diaria utiliza las mismas **86 fechas estivales y 90 invernales** con 24 horas válidas. Las amplitudes se calculan con registros horarios observados de Piedra Carvajal. En verano e invierno, respectivamente, son 3,3 y 4,7 °C para temperatura y 1,9 y 3,2 m/s para rapidez.

Al reducir solo la rapidez, la media del aporte de MP10 en Los Bronces aumentó **82,6 % en verano y 183,7 % en invierno**. El máximo diario invernal del factorial fue **1636,9 µg/m³ el 13 de septiembre**. Al incorporar las variantes del anexo J, el máximo pasó a **1697,8 µg/m³ el 17 de julio**. En Piedra Carvajal, la mayor media invernal se obtuvo con calentamiento y menor rapidez, y el máximo diario con enfriamiento y menor rapidez. El aumento conjunto superó en **53,3 puntos porcentuales** la suma de los cambios individuales en la media invernal de MP10 en Piedra Carvajal. En seis de los ocho pares de receptor y temporada, el escenario de mayor media difirió del de máximo diario.

## Verificación de la tesis de 91 páginas

El [paquete de verificación del anexo D](complementos/Verificacion_2026-12-13/README.md) reúne los programas y los extractos utilizados para reproducir 27 tablas, comprobar 298 cifras del manuscrito y revisar las entradas de los 3276 casos del diseño principal. Incluye el diagnóstico del emparejamiento horario de Piedra Carvajal y el balance de masa de los 12 263 segmentos viales.

## Reproducción desde la raíz del repositorio

Se requiere Python 3.11 o posterior con las dependencias indicadas. El primer programa comprueba las huellas de las salidas horarias y reconstruye los promedios por fecha civil. El segundo selecciona las nueve configuraciones escalares antes de calcular las medias, los máximos diarios, sus referencias BASE pareadas, el abatimiento equivalente, las interacciones y los cambios de orden.

~~~sh
python -m pip install -r complementos/Reproduccion_doce/requirements.txt
python complementos/Reproduccion_doce/reproducir.py salida_doce
python complementos/Reproduccion_doce/factorial.py salida_doce/Diarios_cuatro_receptores.csv.gz salida_factorial
~~~

La [tabla de selección por receptor](complementos/Reproduccion_doce/factorial/Seleccion.csv) permite consultar los resultados de ambas fracciones. Las tablas principales quedan en **salida_factorial**. La selección entre las doce configuraciones queda en **salida_doce**. Cada salida utiliza un directorio nuevo. Los diagnósticos meteorológicos y la conversión exploratoria de MP10 se calculan con los siguientes comandos.

~~~sh
python -m pip install -r complementos/Analisis_actual/requirements.txt
python complementos/Analisis_actual/amplitudes.py salida_amplitudes
python complementos/Analisis_actual/meteorologia.py salida_meteorologia
python complementos/Analisis_actual/normalizacion_mp10.py salida_normalizacion
~~~

Para reproducir también los [recuentos de MP10](complementos/Reproduccion_doce/factorial/Recuentos_MP10.csv) con la selección del capítulo de resultados se utiliza la tabla diaria normalizada del paso anterior.

~~~sh
python complementos/Reproduccion_doce/factorial.py salida_doce/Diarios_cuatro_receptores.csv.gz salida_factorial_normalizado --normalizados salida_normalizacion/Medias_diarias_MP10_normalizacion_exploratoria.csv
~~~

Los programas distribuidos reproducen el procesamiento de salidas archivadas. El archivo Orden.csv registra las inversiones y los empates de cada pareja en el análisis diario, con la tolerancia de 10⁻¹² µg/m³ de la tesis. La ejecución completa de los modelos requiere insumos meteorológicos y ejecutables externos. El cociente con una referencia de calidad del aire tiene alcance exploratorio para el aporte de los caminos seleccionados.

## Documentación y antecedentes

- [Manuscrito, compilación y huellas digitales](tesis/README.md)
- [Indicadores por escenario y receptor](complementos/Reproduccion_doce/README.md)
- [Meteorología, amplitudes y normalización](complementos/Analisis_actual/README.md)
- [Descarga de ERA5](datos/era5/README.md) e [inventario de salidas WRF](datos/wrf/)
- [Controles y campañas anteriores](complementos/README.md). El programa raíz reproducir.py conserva la campaña histórica de 3314 casos y la comprobación del manifiesto global.
