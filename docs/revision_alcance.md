# Revisión del alcance
Revisor: Francisco Correa (autorrevisión)
Fecha: 2026-11-30

Autorrevisión con la pauta de cinco criterios y el resultado de `python src/Gate3/resumen_ficha.py` delante. Los tres hallazgos son los que más cambiaban la ficha.

- Hallazgo 1 (criterio 5): H2 se comprueba con CA-08, pero CA-08 usa docs/preguntas_prueba.json, que el plan creaba recién en H6; H2 no se podía dar por terminado hasta el final del proyecto.
  Decisión: aceptado. Cambio: el conjunto de 10 preguntas con su DOI y su página esperados pasa a H1 (de 6 h a 7 h) y H6 baja de 12 h a 10,5 h.

- Hallazgo 2 (criterio 4): RF-02 y CA-09 piden "el número de página" sin decir cuál: pypdf numera las páginas del archivo (1, 2, 3...) y la revista imprime otra numeración (por ejemplo 245, 246...), así que quien compruebe CA-09 podía esperar una y recibir la otra.
  Decisión: aceptado. Cambio: RF-02 define que se cita la página del archivo PDF (1 = primera página) y CA-09 anota la página esperada con esa misma numeración.

- Hallazgo 3 (criterio 4): CA-06 solo comprueba que la ficha de una publicación tenga los cinco campos; una ficha con el hospedero o el método equivocados lo pasaría igual, y RF-04 quedaba sin ningún criterio sobre el contenido.
  Decisión: aceptado. Cambio: nuevo CA-12, que compara la ficha generada con una ficha de referencia llenada a mano (al menos 4 de 5 campos coinciden); H4 pasa de 2 h a 2,5 h para llenar esa referencia.

Acierto: el alcance está calculado y no estimado a ojo: el MVP usa 19 h de las 20 h netas, cubre las tres capas obligatorias y cada requerimiento que quedó fuera tiene su motivo escrito, incluida la integración con el servicio de identificación, que se reemplaza por una versión con datos simulados.
