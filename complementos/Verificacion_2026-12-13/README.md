# Verificación de los resultados del manuscrito

El [paquete de cálculos](Calculos.zip) contiene las series, los extractos de entrada, los programas y las tablas de referencia del anexo D. Se descarga y se extrae en una carpeta. Las [fuentes de la tesis](../../tesis/Fuentes_LaTeX_2026-12-13.zip) se extraen en otra carpeta para el último control.

El paquete reproduce el procesamiento de salidas archivadas y permite comprobar los resultados de la tesis. Contiene los programas del anexo D, tablas de referencia y extractos de datos. Los archivos de los modelos se utilizan como antecedentes. La ejecución completa de WRF y AERMOD queda fuera de este procedimiento.

## Ejecución

Los comandos se ejecutan desde la carpeta que contiene este archivo, con Python 3.12 y las comprobaciones de Python activas. Se conservan las versiones de las bibliotecas usadas en la verificación. El último comando recibe como argumento la carpeta de las fuentes de la tesis ya extraídas, donde se encuentra main.tex.

~~~sh
python -m pip install -r requirements.txt
python reproducir_revision.py
python Controles/verificar_controles.py
python reloj.py
python comprobar_tablas.py "ruta/al/proyecto"
~~~

## Qué se verifica

- **reproducir_revision.py** utiliza una carpeta temporal para calcular 27 tablas y compararlas con los CSV de referencia. Los datos horarios del paquete Reproduccion_doce corresponden a la revisión 60a4c2e del repositorio. El archivo manifest.json identifica cuatro series y cuatro tablas por SHA-256.
- **audit.py** reconstruye las fechas civiles desde las marcas de fin de intervalo. Para el diseño principal se seleccionan BASE y ocho configuraciones escalares en los días de 24 horas válidas comunes. Las tres variantes con sufijo INV se conservan en columnas separadas. Las medias y los máximos diarios se comparan por receptor, temporada y fracción.
- **influence.py** recalcula las medias y la interacción tras omitir una fecha o un bloque de días. El contraste de interacción equivale a la media conjunta menos las dos medias de perturbación individual más BASE. Su forma relativa se obtiene al dividir por la media BASE de la misma muestra y multiplicar por 100.
- **met.py y complemento.py** comprueban las métricas, los pares por hora, la dirección, el viento débil, la contribución de horas específicas a los máximos y las inversiones del orden de los aportes. Las diferencias meteorológicas tienen el signo observación menos WRF. Los extractos de onsite.dat incluyen la cabecera y los niveles de 2 y 10 m de cada perfil. Los 18 archivos met.IN1 documentan las opciones de procesamiento.
- **inventario.py y tasas.py** utilizan el extracto inventario/datos.npz para comprobar las masas, los factores y la asignación de tasas por segmento. Las huellas de 364 archivos horarios se comparan con inventario/huellas_emi.csv. La tabla de diciembre contrasta dos asignaciones de masa.
- **Controles/verificar_controles.py** comprueba 3276 entradas correspondientes a las nueve configuraciones, 40 receptores y 12 263 segmentos de emisión. El archivo control.csv asocia cada caso con las entradas comprimidas en entradas.zip. También se comprueba el episodio del 17 de julio en la variante con giro.
- **reloj.py** utiliza dos tablas de complementos/reloj/paquete. El RMSE se calcula sobre los pares horarios. Para obtener la desviación estándar se promedia primero la discrepancia de cada día y se utiliza el denominador de muestra. El porcentaje se refiere a la hora civil con interpolación. Se contrastan dos temporadas, cuatro convenciones horarias, dos operadores y cuatro variables. Este diagnóstico emplea 31 días estivales y 29 invernales. Las amplitudes del diseño principal se obtienen directamente de los registros observados de cada temporada.
- **comprobar_tablas.py** coteja 298 cifras de las tablas de la tesis, así como los escenarios y fechas de los máximos. Se utiliza la edición de las fuentes del 13 de diciembre de 2026.

Los nombres MP10 y MP25 identifican las dos fracciones de material particulado. Las concentraciones se expresan en µg/m³. Los números de los archivos CSV usan el punto decimal. El repositorio documenta por separado la conversión exploratoria de volumen y los controles de campañas anteriores.

SHA-256 del paquete de cálculos en esta edición

6f9b306b23151053400c75811e6ba467879b65bcb3a633a13c513a73f6acb954
