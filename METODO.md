# Método vigente, procedencia y niveles de reproducción

Esta descripción corresponde al manuscrito cotejado el 13 de diciembre de 2026. El procedimiento histórico de discrepancias y ternas se conserva en [historico/METODO.md](historico/METODO.md).

## Cadena y diseño actual

ERA5 proporciona las condiciones de entrada de WPS y WRF. MMIF extrae la columna meteorológica. Las perturbaciones se aplican a los perfiles ONSITE. AERMET genera los archivos SFC y PFL que utiliza AERMOD para calcular el aporte vial. Se mantienen fuentes, emisiones, terreno y receptores entre escenarios. La muestra estacional observada define SD(T) y SD(WS), con denominador N−1 y al menos 18 registros conjuntos por día. Los datos de ajuste histórico de discrepancias no se utilizan como amplitudes del diseño final.

El factorial escalar cruza los niveles a y b del conjunto {−1, 0, +1}. La temperatura se calcula como T′ = T + a σ_T w_T(z) y la rapidez como WS′ = max(0, WS + b σ_WS w_WS(z)). La ampliación vectorial define q = WS − σ_WS w_WS(z), WS′ = |q| y gira la dirección 180° si q < 0. Se utiliza la desviación estándar de la rapidez. La función cúbica de atenuación conserva amplitud completa en la altura de referencia y la anula en la altura de mezcla BASE. La simulación original de WRF y los flujos de entrada permanecen fijos.

## Calendario y agregación

Un caso es una fecha de ejecución, escenario y fracción. El factorial principal comprende 3276 casos y el ensayo vectorial del anexo J agrega 1092, con un total de 4368 casos y 16 controles entre plataformas adicionales. Las salidas comparables incorporan 2150/2205 horas estivales/invernales por receptor. La selección diaria utiliza 86/90 fechas civiles de 24 horas comunes. La media de todas las horas de ventana es un indicador diferente. Los códigos AERMOD indican la hora de término. El calendario invernal se reconstruye desde UTC−4 fijo hacia UTC y luego `America/Santiago`.

Se agregan las horas de cada escenario antes de seleccionar su máximo diario o media estacional. El contraste de interacción se calcula como J_combinado − J_T − J_WS + J_BASE, sobre las mismas fechas y con el mismo operador de viento. Se conservan aumentos y disminuciones. En el factorial, seis parejas de receptores, ocho alternativas, dos temporadas y dos fracciones generan 192 contrastes de orden estacional. El orden de las medias se conserva en todos ellos, aunque cambia en días particulares. La comparación ampliada con las tres variantes vectoriales comprende 264 contrastes.

## Análisis incorporados al manuscrito

La [normalización exploratoria](complementos/Analisis_actual/README.md) usa presión superficial y temperatura WRF por receptor y fin de intervalo, comunes a los escenarios. La conversión se aplica una vez a cada hora bajo el supuesto de que la salida de AERMOD corresponde al volumen ambiental. Se utiliza la expresión C_N,h = C_h (101325/P_h) ((T2_h+273,15)/298,15). Se normaliza cada hora antes de promediar. El archivo diario normalizado permite seleccionar las mismas nueve columnas del factorial para comparar BASE con el escenario de mayor media en cada receptor. Los recuentos por encima de la referencia describen el aporte vial y no representan cumplimiento normativo ni concentración ambiental total.

Los ciclos diarios se calculan desde los pares archivados de observaciones y WRF. El muestreo conserva el minuto original e interpola componentes del viento antes de obtener la rapidez. Las bandas temporales 5–95 % no son probabilidades de la concentración. Para la humedad se utilizan los pares extraídos de las variables de WRF.

El [contraste del horario](complementos/reloj/paquete/README.md) reúne 734 horas de 31 días de verano y 686 horas de 29 días de invierno. El programa reloj.py del [paquete de verificación](complementos/Verificacion_2026-12-13/README.md) calcula el RMSE horario y la desviación estándar de las discrepancias medias diarias. En invierno, al interpretar las marcas en UTC en vez de en hora civil y conservar la interpolación, esta última disminuyó 11,94 % para la temperatura y 3,63 % para la rapidez.

## Niveles de reproducción

| Material | Alcance comprobable |
|---|---|
| `complementos/Reproduccion_doce` | Reconstrucción diaria desde datos horarios, selección de nueve configuraciones con factorial.py y contraste ampliado de doce con reproducir.py |
| `complementos/Analisis_actual` | Normalización exploratoria, recuentos, métricas y ciclos desde factores, calendarios y pares archivados |
| `complementos/Verificacion_2026-12-13` | Tablas e indicadores, diagnóstico horario, controles de geometría y reconstrucción de tasas de emisión desde extractos |
| `tesis` | PDF de 91 páginas, fuentes LaTeX y figuras de la edición vigente |
| `datos/aermod`, `datos/aermet`, programas raíz | Reconstrucción de entradas y resultados de los 3314 casos históricos, no de todos los 4368 finales |
| `datos/era5`, `datos/wrf` | Documentación de descargas e inventarios; NetCDF y parte de los antecedentes de integración permanecen externos |

Los [datos compactos y los programas de las campañas históricas](historico/METODO.md) se conservan con sus propios formatos y comandos. El alcance de la verificación del manuscrito es la reproducción del procesamiento a partir de las series y los extractos archivados. Ejecutar de nuevo los modelos completos requiere los insumos nativos y los ejecutables correspondientes.

## Meteorología y alcance de la comparación

Las exportaciones WRF del repositorio corresponden a selecciones de las ventanas de análisis. El cotejo de cabeceras del manuscrito examinó 952 archivos nativos de los tres dominios y 36 opciones comparables. El inventario de exportaciones del dominio d03 y las cabeceras utilizadas para el cotejo corresponden a conjuntos distintos.

La tesis compara la simulación con la estación Piedra Carvajal y utiliza una columna de dispersión situada a 7,5 km de ella. El inventario vial representa los caminos seleccionados de la operación base de 2017. El cálculo del titular con CALPUFF considera un conjunto más amplio de fuentes. La sección 9.1 reúne las líneas de trabajo futuro.
