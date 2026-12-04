# Manuscrito del 4 de diciembre de 2026

**Sensibilidad del aporte vial de MP10 y MP2,5 a perturbaciones meteorológicas en terreno cordillerano: el caso Los Bronces Integrado**

- [Tesis en PDF, 81 páginas](Tesis_2026-12-04.pdf)
- [Fuentes LaTeX y figuras](Fuentes_LaTeX_2026-12-04.zip)
- [Huellas SHA-256 de los archivos](Version.json)

El escrito corresponde a la versión preparada para revisión académica. La portada consigna la comisión por confirmar. El análisis principal compara nueve configuraciones de temperatura y rapidez. El anexo J examina tres variantes adicionales con inversión del viento.

## Compilación

Tras extraer el ZIP, se ejecuta la siguiente secuencia en la carpeta de main.tex con los paquetes LaTeX de la plantilla.

~~~sh
pdflatex -halt-on-error main.tex
bibtex main
pdflatex -halt-on-error main.tex
pdflatex -halt-on-error main.tex
~~~

La plantilla imprime la fecha local de compilación. La huella de Version.json identifica el PDF distribuido. La copia pública de las fuentes omite un comentario de trabajo de la portada sobre la comisión.

El [procedimiento de reproducción](../README.md) parte de las salidas horarias archivadas. La [edición del 26 de noviembre](https://github.com/WhoasDann/Tesis-EVALUACION-CRITICA-DE-LA-MODELACION-DE-LA-CALIDAD-DEL-AIRE/tree/c9af554841e378c8deabb331b354be660ce6b733/tesis) presenta el conjunto ampliado de doce configuraciones.
