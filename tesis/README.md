# Manuscrito del 13 de diciembre de 2026

**Sensibilidad del aporte vial de MP10 y MP2,5 a perturbaciones meteorológicas en terreno cordillerano: el caso Los Bronces Integrado**

- [Tesis en PDF, 91 páginas](Tesis_2026-12-13.pdf)
- [Fuentes LaTeX, plantilla y figuras utilizadas](Fuentes_LaTeX_2026-12-13.zip)
- [Identificación de archivos y huellas SHA-256](Version.json)
- [Cálculos y programas del anexo D](../complementos/Verificacion_2026-12-13/README.md)

La fecha de la portada corresponde al 11 de diciembre de 2026. El 13 de diciembre identifica la edición del repositorio. El capítulo de resultados reúne las nueve configuraciones escalares. El anexo J examina por separado las tres variantes con inversión del viento. El anexo G distingue el RMSE de los pares horarios de la dispersión entre las discrepancias medias de cada día.

## Compilación

El ZIP se extrae en una carpeta nueva. La secuencia siguiente se ejecuta desde la carpeta que contiene main.tex, con las dependencias de la plantilla disponibles.

~~~sh
pdflatex -no-shell-escape -halt-on-error main.tex
bibtex main
pdflatex -no-shell-escape -halt-on-error main.tex
pdflatex -no-shell-escape -halt-on-error main.tex
pdflatex -no-shell-escape -halt-on-error main.tex
~~~

La compilación de control reprodujo el texto y la imagen de las 91 páginas a 72 ppp. La huella SHA-256 identifica el PDF publicado, incluidos sus metadatos de compilación.

## Ediciones anteriores

Se conservan las versiones del [4 de diciembre](Tesis_2026-12-04.pdf) y del [26 de noviembre](Tesis_2026-11-26.pdf). La [documentación principal](../README.md) describe los cálculos correspondientes a la edición vigente.
