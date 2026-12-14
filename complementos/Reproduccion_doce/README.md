# Indicadores del factorial y del ensayo complementario

El capítulo de resultados utiliza nueve configuraciones escalares. Para reconstruir sus indicadores se ejecuta primero reproducir.py y, sobre las medias diarias resultantes, factorial.py. Los [comandos de la raíz](../../README.md) permiten ejecutar ambas etapas. Se obtienen 144 medias, 16 selecciones por receptor, temporada y fracción, 64 contrastes de interacción y 192 comparaciones por pareja. La fecha y BASE del mismo día acompañan a cada máximo.

En la tabla Orden.csv, dias_empatados cuenta las fechas en que la diferencia absoluta entre los aportes de dos receptores es menor o igual que 10⁻¹² µg/m³ en BASE o en el escenario comparado. Los cambios de signo entre diferencias que superan esta tolerancia se cuentan en dias_invertidos. El [paquete del anexo D](../Verificacion_2026-12-13/README.md) reproduce los recuentos agregados de la tabla 7.8.

## Salidas del programa de doce configuraciones

Este paquete reproduce los indicadores de la campaña final de 4368 casos a partir de las concentraciones horarias comunes archivadas para un panel de 40 receptores. El programa comprueba los resultados de Los Bronces, Piedra Carvajal, Sulfatos y La Paloma. La carpeta reúne los datos horarios, el código, las dependencias y las tablas de referencia.

## Ejecución

Las dependencias fijadas requieren Python 3.11 o posterior. La ejecución se comprobó con Python 3.13.9; las versiones efectivamente ensayadas se registran en ENTORNO.json. Desde esta carpeta:

```sh
python -m pip install -r requirements.txt
python reproducir.py salida
```

La carpeta de salida debe ser nueva. El programa verifica SHA-256 de los insumos, reconstruye el calendario desde las marcas AERMOD (hora de término), convierte el invierno desde UTC−4 fijo al reloj civil de Santiago y admite solo días con 24 horas comunes. Compara 86 días de verano y 90 de invierno. Los archivos de entrada contienen 2150 y 2205 horas comunes por receptor, respectivamente. No se imputan horas.

Se reconstruyen 192 medias, 16 selecciones de mayor media y máximo diario, 96 contrastes de interacción y 264 comparaciones del orden de las medias. Los resultados se cotejan con las tablas de referencia después del cálculo. La tolerancia de 1e-9 µg/m³ se aplica al cotejo aritmético de las agregaciones.

## Escenarios y límites

T_MINUS/T_PLUS corresponden a BASE −/+ σ_T. WS_MINUS/WS_PLUS corresponden a BASE −/+ σ_WS. Los nombres combinados modifican ambos factores. En el manuscrito vigente, el ajuste vectorial se distingue mediante σ con subíndice WS y flecha vectorial (σ_WS⃗). Los identificadores de archivo se conservan por trazabilidad: el sufijo INV permite inversión de 180° cuando la resta firmada de rapidez atraviesa cero; sin INV se limita la rapidez a cero. Las amplitudes proceden de la desviación estándar muestral de observaciones horarias por temporada, no de discrepancias con WRF ni de medias diarias.

Este paquete permite reproducir indicadores desde salidas horarias ya generadas. No incluye los ejecutables, todos los insumos nativos ni una repetición completa de WRF–MMIF–AERMET–AERMOD. Los cuatro CSV horarios incorporan el calendario y la máscara común auditados; no sustituyen las salidas nativas conservadas en el archivo del proyecto. No asigna probabilidades, valida transferencia física ni acredita un peor caso regulatorio. Los resultados son aportes viales parciales y no concentración ambiental total.

El manuscrito vigente y sus fuentes están en [tesis](../../tesis/README.md). Los recuentos con normalización exploratoria y los ciclos meteorológicos se reproducen con [Analisis_actual](../Analisis_actual/README.md). La tolerancia aritmética no representa validación física ni tolerancia de convergencia de los modelos.
